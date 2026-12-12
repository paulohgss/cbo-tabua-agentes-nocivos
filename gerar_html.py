# -*- coding: utf-8 -*-
"""Gera cbo.html (consulta offline da CBO 2002 + tábuas de conversão CBO94 -> CBO2002).
Uso: python gerar_html.py   (rodar na pasta que contém 'ESTRUTURA CBO', 'TABUA-CONVERSAO-CBO', 'USUARIO MEDIO')
"""
import csv, json, os
from collections import defaultdict, OrderedDict

BASE = os.path.dirname(os.path.abspath(__file__))
EST = os.path.join(BASE, 'ESTRUTURA CBO')


def rd(path):
    with open(path, encoding='latin1', newline='') as f:
        rows = list(csv.reader(f, delimiter=';'))
    return [r for r in rows[1:] if r and any(c.strip() for c in r)]


def tab(nome):
    return OrderedDict((r[0].strip(), r[1].strip()) for r in rd(os.path.join(EST, nome)))


gg = tab('CBO2002 - Grande Grupo.csv')
sgp = tab('CBO2002 - SubGrupo Principal.csv')
sg = tab('CBO2002 - SubGrupo.csv')
fam = tab('CBO2002 - Familia.csv')
oc = tab('CBO2002 - Ocupacao.csv')

sin = defaultdict(list)
for r in rd(os.path.join(EST, 'CBO2002 - Sinonimo.csv')):
    t = ';'.join(r[1:]).strip().rstrip(';').strip()
    if t and t not in sin[r[0].strip()]:
        sin[r[0].strip()].append(t)

# Perfil ocupacional: catálogo de atividades por família + índices por ocupação
fam_at = defaultdict(OrderedDict)      # fam -> (sigla, cod, nome) -> idx
fam_area = defaultdict(dict)           # fam -> sigla -> nome da área
occ_idx = defaultdict(list)
for r in rd(os.path.join(EST, 'CBO2002 - PerfilOcupacional.csv')):
    f, o, sig, area, cod = r[3].strip(), r[4].strip(), r[5].strip(), r[6].strip(), r[7].strip()
    nome = ';'.join(r[8:]).strip().rstrip(';').strip()
    fam_area[f].setdefault(sig, area)
    key = (sig, cod, nome)
    d = fam_at[f]
    if key not in d:
        d[key] = None
    occ_idx[o].append(key)

def ordkey(k):
    sig, cod, _ = k
    return (sig, int(cod) if cod.isdigit() else 0, k[2])

perf = {}
fam_pos = {}
for f, d in fam_at.items():
    keys = sorted(d.keys(), key=ordkey)
    fam_pos[f] = {k: i for i, k in enumerate(keys)}
    perf[f] = {'a': fam_area[f], 't': [[k[0], k[1], k[2]] for k in keys]}

occ_at = {}
for o, keys in occ_idx.items():
    f = o[:4]
    idx = sorted(set(fam_pos[f][k] for k in keys))
    if len(idx) != len(perf[f]['t']):
        occ_at[o] = idx

def conv(path):
    out = []
    for r in rd(path):
        a, b = r[0].strip(), r[1].strip()
        if a and b:
            out.append([a, b])
    return out

conv_pg = conv(os.path.join(BASE, 'TABUA-CONVERSAO-CBO', 'CBO94 - CBO2002 - Conversao.csv'))
conv_90 = conv(os.path.join(BASE, 'USUARIO MEDIO', 'CBO94 - CBO2002 - Conversao com 90.csv'))
pg_set = {tuple(x) for x in conv_pg}
# tábua única: [cbo94, cbo2002, 1 se consta na tábua público geral]
conv_all = [[a, b, 1 if (a, b) in pg_set else 0] for a, b in conv_90]
for a, b in conv_pg:
    if (a, b) not in {tuple(x[:2]) for x in conv_all}:
        conv_all.append([a, b, 1])

# ---------------- camada de triagem de agentes nocivos (agentes.py) ----------------
import re, unicodedata, sys
sys.path.insert(0, BASE)
import agentes as AG

def nrm(s):
    return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()

ag_meta, agf, agt = [], {}, {}
TN0 = re.compile(AG.TIT_NEG)
for a in AG.AGENTES:
    ra, rt = re.compile(a['atv']), re.compile(a['tit'])
    rn = re.compile(a['neg']) if a.get('neg') else None
    ag_meta.append({k: a[k] for k in ('id', 'nome', 'grupo', 'nr15', 'aval', 'crit', 'dec', 'adm', 'jur')})
    for f, P in perf.items():
        hits = [i for i, t in enumerate(P['t']) if ra.search(nrm(t[2])) and not (rn and rn.search(nrm(t[2])))]
        if hits:
            agf.setdefault(f, {})[a['id']] = hits
    tn = re.compile(AG.TIT_NEG + ('|' + a['tneg'] if a.get('tneg') else ''))
    for o, t in oc.items():
        if TN0.search(nrm(t)):
            continue  # título principal de direção, ensino, pesquisa ou comércio
        for x in [t] + sin.get(o, []):
            nx = re.sub(r'\((exceto|exclusive)[^)]*\)| - (exceto|exclusive).*$|,? (exceto|exclusive) .*$', '', nrm(x))
            if rt.search(nx) and not tn.search(nx):
                agt.setdefault(o, {})[a['id']] = x
                break

cat_meta, catm = [], {}
# Portaria DIRBEN 991, art. 303: auxiliar/ajudante de atividade do Anexo III (só itens dos decretos)
AUXP = re.compile(r'^(auxiliar|ajudante|atendente)( de| da| do| das| dos| em| na| no)? ')
# cláusulas de exceção nos títulos ("(exceto ...)", "- exclusive ...") não podem casar como afirmação
EXC = re.compile(r'\((exceto|exclusive)[^)]*\)| - (exceto|exclusive).*$|,? (exceto|exclusive) .*$')

def auxflag(c, nx):
    """None = sem ressalva; 'a' = art. 303 caput (provar mesmas condições); 'n' = art. 303 § 2º (não admitido)."""
    if c.get('j'):
        return None
    if re.match(r'(auxiliar|tecnico)( de| em) enfermagem', nx):
        return None  # § 1º, I
    if re.match(r'(atendente|ajudante)( de| em) enfermagem', nx):
        return 'a'   # § 1º, II
    if not AUXP.match(nx) or nx.startswith('atendente') or re.search(r'ajudante|auxiliar', nrm(c['x'])):
        return None
    return 'n' if c['c'].startswith('2.1.') else 'a'  # 2.1.x: profissões de formação específica
for i, c in enumerate(AG.CATEGORIAS):
    rp = re.compile(c['r'])
    ng = c.get('neg', AG.CAT_NEG)
    rn = re.compile(ng) if ng else None
    cat_meta.append({k: c[k] for k in ('d', 'c', 'n', 't', 'x', 'obs', 'adm', 'jur', 'j', 'al') if c.get(k)})
    for o, t in oc.items():
        if rn and rn.search(nrm(t)):
            continue
        hit = None
        cands = [t] + sin.get(o, [])
        for x in cands:  # prefere correspondência direta que não seja auxiliar/ajudante
            nx = EXC.sub('', nrm(x))
            if rn and rn.search(nrm(x)):
                continue
            if rp.search(nx):
                f = auxflag(c, nx)
                if not f:
                    hit = [i, x]
                    break
                if not hit:
                    hit = [i, x, f]
        if not hit and not c.get('j'):
            for x in cands:
                nx = EXC.sub('', nrm(x))
                m = AUXP.match(nx)
                if m and not (rn and rn.search(nrm(x))) and rp.search(nx[m.end():]):
                    hit = [i, x, auxflag(c, nx) or 'a']
                    break
        if hit:
            catm.setdefault(o, []).append(hit)

data = {
    'gg': gg, 'sgp': sgp, 'sg': sg, 'fam': fam, 'oc': oc,
    'sin': sin, 'perf': perf, 'occAt': occ_at, 'conv': conv_all,
    'ag': ag_meta, 'agf': agf, 'agt': agt, 'cat': cat_meta, 'catm': catm,
    'gen': AG.GERAL, 'catgen': AG.CAT_GERAL, 'alerta': AG.ALERTA,
}

js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
js = js.replace('</', '<\\/')
with open(os.path.join(BASE, 'template.html'), encoding='utf-8') as f:
    tpl = f.read()
html = tpl.replace('/*__DATA__*/null', js)
out = os.path.join(BASE, 'cbo.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print('ok', out, f'{len(html)/1e6:.1f} MB',
      {k: len(v) for k, v in data.items()})
