# Como colaborar

Obrigado pelo interesse! Este projeto vive de correções feitas por quem usa a CBO no dia a dia: advogados, peritos, servidores, técnicos de segurança do trabalho e desenvolvedores.

## Formas de ajudar

### 1. Relatar um problema (sem programar)

Abra uma [issue](../../issues) e informe:

- **Falso positivo:** uma ocupação que recebeu um indício ou uma categoria que não faz sentido. Informe o código CBO, o agente ou item do decreto e o motivo.
- **Falso negativo:** uma ocupação que deveria ter aparecido e não apareceu.
- **Norma ou precedente desatualizado:** informe o número (tema, súmula, PUIL, artigo), o texto vigente e um link para a fonte oficial.
- **Problema na interface:** informe o navegador e o sistema, a rota (por exemplo, `cbo.html#c=715210`) e, se possível, uma captura de tela.

### 2. Corrigir padrões de busca

Os padrões ficam em `agentes.py`:

| Onde | O que alterar |
|---|---|
| `AGENTES` | `atv` (atividades), `tit` (título/sinônimos), `neg` (exclusões nas atividades) |
| bloco `_ag(...)` | ajustes pontuais de agentes, incluindo `tneg` (exclusões no título) |
| `CATEGORIAS` | itens dos decretos: `r` (padrão) e `neg` (exclusões) |
| bloco `_rx(...)` | ajustes pontuais das categorias |
| `TIT_NEG`, `CAT_NEG` | exclusões gerais |

Regras de escrita:

- Os padrões são expressões regulares Python aplicadas ao texto **sem acentos e em minúsculas**: escreva `refrigeracao`, e não `refrigeração`.
- Use `\b` para limitar palavras. Por exemplo, `\bmangues?\b` evita casar com "mangueira".
- Prefira termos específicos a termos genéricos. Um padrão que traz centenas de ocupações quase sempre está errado.

**Antes e depois de cada alteração**, gere o HTML e compare o que mudou:

```bash
python gerar_html.py
```

A última linha mostra os totais (por exemplo, `catm` = ocupações com categoria; `agt` = ocupações com indício pelo título). No pull request, descreva quais ocupações entraram e saíram.

### 3. Atualizar normas e jurisprudência

As referências ficam na seção **"NORMAS ADMINISTRATIVAS DO INSS E JURISPRUDÊNCIA"** de `agentes.py`:

- `adm(fonte, texto)`: norma administrativa do INSS.
- `jur(fonte, texto, k, alerta)`: precedente judicial. O `k` é um destes:
  - `'amp'`: ampliação que o INSS não aplica;
  - `'res'`: restrição;
  - `'vin'`: vinculante e já seguido pelo INSS;
  - `'con'`: controvertido.

Exigências:

- **Toda tese deve ser conferida no texto oficial**, ou em base de jurisprudência confiável. Indique a fonte no pull request.
- Transcreva a tese literalmente sempre que possível. Se for um resumo, diga isso no alerta (por exemplo, "Resumo: confira o texto integral").
- Quando um tema for revisto ou superado (como o Tema 1031/STJ, superado pelo Tema 1209/STF), atualize ou remova o item. Não deixe a tese antiga como se estivesse vigente.
- Indique a data do julgamento quando for relevante.

### 4. Melhorar a interface

A interface fica em `template.html` (HTML, CSS e JavaScript puros, sem bibliotecas). Os dados são injetados no lugar de `/*__DATA__*/null`.

Mantenha estas premissas:

- **funciona offline**, num único arquivo, sem CDN nem fontes externas;
- **escape** de todo texto vindo dos dados (função `esc`);
- funciona nos temas claro e escuro (`prefers-color-scheme`) e em telas de celular;
- nada de rastreamento ou analytics;
- as ferramentas WebMCP (`MCP_TOOLS` no `template.html`) devem continuar **somente leitura**, devolver JSON serializável e incluir o aviso de triagem. Se mudar o formato dos dados, atualize as ferramentas também.

## Fluxo de contribuição

1. Faça um *fork* do repositório.
2. Crie um branch com nome descritivo, como `corrige-frio-frigorifico` ou `tema-1209-stf`.
3. Faça as alterações e rode `python gerar_html.py`.
4. Abra o `cbo.html` e confira as rotas afetadas.
5. Faça *commit* dos arquivos-fonte **e** do `cbo.html` regerado.
6. Abra um *pull request* explicando:
   - o que mudou e por quê;
   - a fonte da norma ou do precedente, se houver;
   - as ocupações que entraram ou saíram da triagem.

## Dados da CBO

Os CSVs em `ESTRUTURA CBO/`, `TABUA-CONVERSAO-CBO/` e `USUARIO MEDIO/` são os arquivos oficiais do MTE, em latin1 com separador `;`.

- **Não os edite à mão.** Para atualizar a CBO, substitua os arquivos pelos de uma nova versão oficial e informe a data da versão no pull request.
- O `.gitattributes` impede a conversão de fim de linha desses arquivos.

## Conduta

Seja respeitoso e objetivo. Discordâncias sobre interpretação jurídica são normais: fundamente com a fonte e registre a divergência no alerta do item (`'con'`) em vez de apagar a outra posição.

## Aviso

Contribuições não constituem parecer jurídico. A ferramenta é de triagem, e a responsabilidade pelo uso das informações é de quem as utiliza.
