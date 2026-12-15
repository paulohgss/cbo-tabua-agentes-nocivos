# -*- coding: utf-8 -*-
"""Camada de TRIAGEM de agentes nocivos sobre a CBO 2002.

Não é enquadramento: cada agente tem padrões (regex sobre texto normalizado — minúsculo, sem acento)
que procuram INDÍCIOS nas atividades do perfil ocupacional e nos títulos/sinônimos das ocupações.
A exposição efetiva depende de prova (PPP, LTCAT, laudo, perícia).

Para ajustar: edite os padrões 'atv' (atividades) e 'tit' (títulos e sinônimos) e rode gerar_html.py.
"""

P53 = 'até 05/03/1997'
P83 = 'até 05/03/1997'
P2172 = '06/03/1997 a 06/05/1999'
P3048 = 'desde 07/05/1999'
CAT = 'até 28/04/1995 (categoria profissional)'

D53 = 'Dec. 53.831/64'
D83 = 'Dec. 83.080/79 – Anexo I'
D83II = 'Dec. 83.080/79 – Anexo II'
D2172 = 'Dec. 2.172/97 – Anexo IV'
D3048 = 'Dec. 3.048/99 – Anexo IV'


def it(dec, cod, nome, per, tempo, txt):
    return {'d': dec, 'c': cod, 'n': nome, 'p': per, 't': tempo, 'x': txt}


AGENTES = [
    # ------------------------------------------------------------------ FÍSICOS
    {
        'id': 'ruido', 'nome': 'Ruído', 'grupo': 'Físico',
        'nr15': 'Anexos 1 (ruído contínuo ou intermitente) e 2 (ruído de impacto)',
        'aval': 'Quantitativa (dosimetria)',
        'crit': [
            'Insalubridade quando a exposição ultrapassa os limites de tolerância do Anexo 1 (85 dB(A) para 8 h diárias) ou do Anexo 2 (ruído de impacto).',
            'Para tempo especial, o limite muda com a época: acima de 80 dB (até 05/03/1997), acima de 90 dB (06/03/1997 a 18/11/2003), acima de 85 dB(A) de 19/11/2003 a 31/12/2003 (NEN facultativo) e NEN acima de 85 dB(A) desde 01/01/2004.',
        ],
        'dec': [
            it(D53, '1.1.6', 'Ruído', P53, '25', 'Trabalhos sujeitos aos efeitos de ruídos industriais excessivos — Caldeireiros, operadores de máquinas pneumáticas, de motores, turbinas e outros. (locais com ruídos acima de 80 decibéis)'),
            it(D83, '1.1.5', 'Ruído', P83, '25', 'Calderaria; usinas geradoras de eletricidade (sala de turbinas e geradores); exposição permanente a ruído acima de 90 db; operação com máquinas pneumáticas; cabinas de prova de motores de avião.'),
            it(D2172, '2.0.1', 'Ruído', P2172, '25', 'Exposição permanente a níveis de ruído acima de 90 decibéis.'),
            it(D3048, '2.0.1', 'Ruído', 'até 18/11/2003: > 90 dB · desde 19/11/2003: NEN > 85 dB(A)', '25', 'a) exposição a Níveis de Exposição Normalizados (NEN) superiores a 85 dB(A) (redação do Dec. 4.882/2003).'),
        ],
        'atv': r'\bruidos?\b|protetor(es)? auricular|abafador|\bmartelete|perfuratriz|britador|britag|\bmoinhos?\b|motosserra|rocadeira|serra circular|serra[- ]fita|\bcompressor|bate-estaca|\bteares?\b|\btear\b|esmerilh|rebarb|caldeirar|\bprensas?\b|turbina|grupos? geradores?|jato de areia|jateamento|\brebit|\bmarreta|britadeira|lixadeira|plaina|desempenadeira|tupia',
        'neg': r'ruidos? (estranhos|anormais|suspeitos)|barulhos|sons e ruidos|medir ruidos|eliminacao de ruidos|reducao (de|dos) ruidos|ruidos do ambiente|(luz|iluminacao)[^.]*ruido|sons discursivos',
        'tit': r'caldeireir|marteleteiro|britador|operador de (martelete|perfuratriz|motosserra|britador|prensa|serra|moinho)|tecelao|rebitador|esmerilhador|motosserrista|jateador|serrador',
    },
    {
        'id': 'calor', 'nome': 'Calor', 'grupo': 'Físico',
        'nr15': 'Anexo 3 — Limites de tolerância para exposição ao calor',
        'aval': 'Quantitativa (IBUTG × taxa metabólica, NHO 06)',
        'crit': [
            '1.1 O objetivo deste Anexo é estabelecer critério para caracterizar as atividades ou operações insalubres decorrentes da exposição ocupacional ao calor em ambientes fechados ou ambientes com fonte artificial de calor.',
            '1.1.1 Este Anexo não se aplica a atividades ocupacionais realizadas a céu aberto sem fonte artificial de calor.',
            '2.3 São caracterizadas como insalubres as atividades ou operações realizadas em ambientes fechados ou ambientes com fonte artificial de calor sempre que o IBUTG (médio) medido ultrapassar os limites de exposição ocupacional (Quadro 1) determinados a partir da taxa metabólica das atividades (Quadro 2).',
        ],
        'dec': [
            it(D53, '1.1.1', 'Calor', P53, '25', 'Trabalhos de tratamento térmico ou em ambientes excessivamente quentes. Forneiros, Foguistas, Fundidores, Forjadores, Calandristas, operadores de cabines cinematográficas e outros. (jornada normal em locais com TE acima de 28º)'),
            it(D83, '1.1.1', 'Calor', P83, '25', 'Indústria metalúrgica e mecânica (códigos 2.5.1 e 2.5.2 do Anexo II). Fabricação de vidros e cristais (código 2.5.5 do Anexo II). Alimentação de caldeiras a vapor a carvão ou a lenha.'),
            it(D2172, '2.0.4', 'Temperaturas anormais', P2172, '25', 'a) trabalhos com exposição ao calor acima dos limites de tolerância estabelecidos na NR-15, da Portaria nº 3.214/78.'),
            it(D3048, '2.0.4', 'Temperaturas anormais', P3048, '25', 'a) trabalhos com exposição ao calor acima dos limites de tolerância estabelecidos na NR-15, da Portaria nº 3.214/78.'),
        ],
        'atv': r'\bfornos?\b|fornalha|caldeiras?\b|\bfundicao|\bfundir (metais|metal|o metal|materiais|pecas|ligas|chumbo|vidro|minerio)|metal (liquido|fundido)|metais (liquidos|fundidos)|vidro fundido|\blingot|\bforj(a|ar|amento)\b|vazamento d[oe]|vazar (o )?metal|\btempera\b|recozi|cementa|tratamento termico|cadinho|calandra|\bestufas?\b|\bcoque\b|alto-forno|aciaria|escoria|carvoejament|queimadores?|\bfogao|\bchapa quente|fritadeira|\bfritur|\bvapor\b|torrefa|\bdefum',
        'neg': r'efeito estufa|estufas? (de plantas|agricola)|plantar em estufa|cultivo|reduzir a emissao',
        'tit': r'forneir|foguista|fundidor|forjador|calandrist|vidreir|soprador de vidro|lingoteir|carvoejador|operador de (forno|caldeira|alto-forno|estufa)|tratamento termico|temperador|recozedor|padeiro|caldeireiro|lingotador|vazador',
    },
    {
        'id': 'frio', 'nome': 'Frio', 'grupo': 'Físico',
        'nr15': 'Anexo 9 — Frio',
        'aval': 'Qualitativa (laudo de inspeção no local)',
        'crit': [
            '1. As atividades ou operações executadas no interior de câmaras frigoríficas, ou em locais que apresentem condições similares, que exponham os trabalhadores ao frio, sem a proteção adequada, serão consideradas insalubres em decorrência de laudo de inspeção realizada no local de trabalho.',
            'Atenção: o frio consta dos Decretos 53.831/64 e 83.080/79, mas não do Anexo IV dos Decretos 2.172/97 e 3.048/99.',
        ],
        'dec': [
            it(D53, '1.1.2', 'Frio', P53, '25', 'Trabalhos na indústria do frio — operadores de câmaras frigoríficas e outros. (jornada normal em locais com temperatura inferior a 12º C)'),
            it(D83, '1.1.2', 'Frio', P83, '25', 'Câmaras frigoríficas e fabricação de gelo.'),
        ],
        'atv': r'camaras? frias?|camaras? frigorific|frigorific|congelad|congelament|resfriad|resfriament|tunel de (congelamento|resfriamento)|\bgelo\b|baixas? temperaturas?|refrigerac|refrigerad|\bsorvete',
        'tit': r'frigorific|camara fria|camarista|congelamento|sorveteiro|operador de (camara|tunel) (fria|de congelamento|frigorific)',
    },
    {
        'id': 'umidade', 'nome': 'Umidade', 'grupo': 'Físico',
        'nr15': 'Anexo 10 — Umidade',
        'aval': 'Qualitativa (laudo de inspeção no local)',
        'crit': [
            '1. As atividades ou operações executadas em locais alagados ou encharcados, com umidade excessiva, capazes de produzir danos à saúde dos trabalhadores, serão consideradas insalubres em decorrência de laudo de inspeção realizada no local de trabalho.',
            'Atenção: a umidade consta do Decreto 53.831/64, mas não do Decreto 83.080/79 nem do Anexo IV dos Decretos 2.172/97 e 3.048/99.',
        ],
        'dec': [
            it(D53, '1.1.3', 'Umidade', P53, '25', 'Trabalhos em contato direto e permanente com água — lavadores, tintureiros, operários nas salinas e outros. (jornada normal em locais com umidade excessiva)'),
        ],
        'atv': r'alagad|encharcad|umidade excessiva|\bimers|submers|molhad|\blama\b|lamacent|\bsalinas?\b|lavagem de (roupas?|veiculos?|carros?|pecas|pisos?|tanques?)|lavar (roupas?|veiculos?|carros?)|tinturaria|arrozal|dentro d.agua|\bmangue',
        'tit': r'lavador|lavadeir|salineiro|tintureir|marisqueiro|catador de (caranguejo|mariscos?)|rizicultor|lavanderia',
    },
    {
        'id': 'rad_ion', 'nome': 'Radiações ionizantes', 'grupo': 'Físico',
        'nr15': 'Anexo 5 — Radiações ionizantes',
        'aval': 'Quantitativa (limites da norma CNEN)',
        'crit': ['Insalubridade quando a exposição ultrapassa os limites de dose fixados pela Comissão Nacional de Energia Nuclear (CNEN).'],
        'dec': [
            it(D53, '1.1.4', 'Radiação', P53, '25', 'Trabalhos expostos a radiações para fins industriais, diagnósticos e terapêuticos — Operadores de raios X, de rádium e substâncias radioativas, soldadores com arco elétrico e com oxiacetileno, aeroviários de manutenção de aeronaves e motores, turbo-hélices e outros.'),
            it(D83, '1.1.3', 'Radiações ionizantes', P83, '25', 'Extração de minerais radioativos; reatores nucleares; raios X, rádio e substâncias radioativas para fins industriais, terapêuticos e diagnósticos; fabricação de ampolas de raios X; produtos radioativos; pesquisas em laboratórios.'),
            it(D2172, '2.0.3', 'Radiações ionizantes', P2172, '25', 'Extração e beneficiamento de minerais radioativos; reatores nucleares ou fontes radioativas; exposição aos raios Alfa, Beta, Gama e X, nêutrons e substâncias radioativas para fins industriais, terapêuticos e diagnósticos; pesquisas em laboratórios.'),
            it(D3048, '2.0.3', 'Radiações ionizantes', P3048, '25', 'a) extração e beneficiamento de minerais radioativos; b) minerações com exposição ao radônio; … d) operações com reatores nucleares ou com fontes radioativas; e) trabalhos com exposição aos raios Alfa, Beta, Gama e X, aos nêutrons e às substâncias radioativas para fins industriais, terapêuticos e diagnósticos; f) fabricação e manipulação de produtos radioativos; g) pesquisas e estudos com radiações ionizantes em laboratórios.'),
        ],
        'atv': r'raios?[- ]?x\b|radiolog|radioterap|radioativ|radiac(ao|oes) ionizante|radiograf|gamagraf|medicina nuclear|radiofarmac|radioisotop|tomograf|mamograf|fluorosc|hemodinam|dosimetr|\bradonio|\buranio|\btorio\b|\bcesio|reator(es)? nuclear|acelerador linear|densitometr',
        'tit': r'radiolog|radioterap|tecnic\w* em raio|operador de raio|medicina nuclear|radiograf|dosimetr|fisico medico|tomograf|mamograf|hemodinam|operador de reator|densitometr',
    },
    {
        'id': 'rad_nion', 'nome': 'Radiações não ionizantes', 'grupo': 'Físico',
        'nr15': 'Anexo 7 — Radiações não ionizantes (micro-ondas, ultravioleta, laser)',
        'aval': 'Qualitativa (laudo de inspeção no local)',
        'crit': [
            'Insalubridade das operações que exponham o trabalhador a micro-ondas, ultravioleta e laser sem proteção adequada, caracterizada por laudo de inspeção no local de trabalho. A solda elétrica (arco) é a fonte típica de UV.',
            'Atenção: o Anexo IV dos Decretos 2.172/97 e 3.048/99 não traz radiação não ionizante.',
        ],
        'dec': [
            it(D53, '1.1.4', 'Radiação', P53, '25', 'Operações em locais com radiações capazes de serem nocivas à saúde — infravermelho, ultravioleta, raios X… — soldadores com arco elétrico e com oxiacetileno, aeroviários de manutenção de aeronaves e motores, turbo-hélices e outros.'),
        ],
        'atv': r'\bsold(a|ar|agem|ando)\b|arco eletrico|oxiacetil|oxicorte|macarico|ultraviolet|infravermelh|\blaser\b|micro-?ondas|radiofrequencia|corte (a|por|com) plasma',
        'tit': r'soldador|macariqueiro|oxicortador|cortador a plasma|operador de (corte|maquina) (a|de) (laser|plasma)',
    },
    {
        'id': 'vibracao', 'nome': 'Vibração', 'grupo': 'Físico',
        'nr15': 'Anexo 8 — Vibração',
        'aval': 'Quantitativa (VMB e VCI, NHO 09/10)',
        'crit': [
            'Mãos e braços (VMB): aceleração resultante de exposição normalizada (aren) acima de 5 m/s². Corpo inteiro (VCI): aren acima de 1,1 m/s² ou VDVR acima de 21,0 m/s^1,75.',
            'Para tempo especial após 1997, o Anexo IV cita apenas perfuratrizes e marteletes pneumáticos; o alcance para outras fontes (ex.: VCI de motoristas) é discutido na jurisprudência.',
        ],
        'dec': [
            it(D53, '1.1.5', 'Trepidação', P53, '25', 'Trepidações e vibrações industriais — Operadores de perfuratrizes e marteletes pneumáticos, e outros. (máquinas acionadas a ar comprimido e velocidade acima de 120 golpes por minuto)'),
            it(D83, '1.1.4', 'Trepidação', P83, '25', 'Trabalhos com perfuratrizes e marteletes pneumáticos.'),
            it(D2172, '2.0.2', 'Vibrações', P2172, '25', 'a) trabalhos com perfuratrizes e marteletes pneumáticos.'),
            it(D3048, '2.0.2', 'Vibrações', P3048, '25', 'a) trabalhos com perfuratrizes e marteletes pneumáticos.'),
        ],
        'atv': r'\bmartelete|perfuratriz|rompedor|vibrador|motosserra|rocadeira|lixadeira|esmerilhadeira|compactador|placa vibratoria|furadeira de impacto|britadeira|ferramentas? pneumatic|maquinas? pneumatic|\btrator|escavadeira|retroescavadeira|pa carregadeira|motoniveladora|rolo compactador|colheitadeira|empilhadeira|guindaste',
        'tit': r'motorista de (onibus|caminhao|carreta)|operador de (trator|escavadeira|retroescavadeira|motoniveladora|pa carregadeira|maquinas? de terraplenagem|rolo|colheitadeira|empilhadeira|motosserra|martelete|perfuratriz)|tratorista|marteleteiro|motosserrista|perfurador',
    },
    {
        'id': 'pressao', 'nome': 'Pressão anormal (hiperbárica)', 'grupo': 'Físico',
        'nr15': 'Anexo 6 — Trabalho sob condições hiperbáricas',
        'aval': 'Regras próprias do anexo (ar comprimido e mergulho)',
        'crit': ['Trabalhos sob ar comprimido (tubulões, túneis pressurizados) e trabalhos submersos (mergulho).'],
        'dec': [
            it(D53, '1.1.7', 'Pressão', P53, '25', 'Trabalhos em ambientes com alta ou baixa pressão — escafandristas, mergulhadores, operadores em caixões ou tubulões pneumáticos, e outros.'),
            it(D83, '1.1.6', 'Pressão atmosférica', P83, '20', 'Caixões ou câmaras pneumáticas subaquáticas e tubulões pneumáticos; escafandro; mergulho; ar comprimido em túneis pressurizados.'),
            it(D2172, '2.0.5', 'Pressão atmosférica anormal', P2172, '25', 'Caixões ou câmaras hiperbáricas; tubulões ou túneis sob ar comprimido; operações de mergulho.'),
            it(D3048, '2.0.5', 'Pressão atmosférica anormal', P3048, '25', 'a) trabalhos em caixões ou câmaras hiperbáricas; b) trabalhos em tubulões ou túneis sob ar comprimido; c) operações de mergulho com o uso de escafandros ou outros equipamentos.'),
        ],
        'atv': r'mergulh|escafandr|hiperbar|tubul(ao|oes) pneumatic|sob ar comprimido|camaras? pneumatic|caixao pneumatic|descompressao',
        'tit': r'mergulhador|escafandrista|tubuloneiro|camara hiperbarica',
    },
    # ------------------------------------------------------------------ BIOLÓGICOS
    {
        'id': 'bio', 'nome': 'Agentes biológicos (microrganismos)', 'grupo': 'Biológico',
        'nr15': 'Anexo 14 — Agentes biológicos',
        'aval': 'Qualitativa (rol de atividades)',
        'crit': [
            'Grau máximo — contato permanente com: pacientes em isolamento por doenças infecto-contagiosas, bem como objetos de seu uso, não previamente esterilizados; carnes, glândulas, vísceras, sangue, ossos, couros, pêlos e dejeções de animais portadores de doenças infecto-contagiosas (carbunculose, brucelose, tuberculose); esgotos (galerias e tanques); e lixo urbano (coleta e industrialização).',
            'Grau médio — contato permanente com pacientes, animais ou com material infecto-contagiante, em: hospitais, serviços de emergência, enfermarias, ambulatórios, postos de vacinação e outros estabelecimentos destinados aos cuidados da saúde humana (unicamente o pessoal que tenha contato com os pacientes ou manuseie objetos de seu uso não esterilizados); estabelecimentos de atendimento e tratamento de animais (pessoal que tenha contato com os animais); laboratórios com animais destinados ao preparo de soro, vacinas e outros produtos; laboratórios de análise clínica e histopatologia (pessoal técnico); gabinetes de autópsias, de anatomia e histoanatomopatologia (pessoal técnico); cemitérios (exumação de corpos); estábulos e cavalariças; e resíduos de animais deteriorados.',
        ],
        'dec': [
            it(D53, '1.3.1', 'Carbúnculo, Brucela, Mormo e Tétano', P53, '25', 'Trabalhos permanentes expostos ao contato direto com germes infecciosos — Assistência Veterinária, serviços em matadouros, cavalariças e outros.'),
            it(D53, '1.3.2', 'Germes infecciosos ou parasitários humanos — Animais', P53, '25', 'Trabalhos permanentes expostos ao contato com doentes ou materiais infecto-contagiantes — assistência médica, odontológica, hospitalar e outras atividades afins.'),
            it(D83, '1.3.1 a 1.3.5', 'Agentes biológicos', P83, '25', 'Contato com produtos de animais infectados; animais doentes e materiais infecto-contagiantes; laboratórios de soros e vacinas; doentes ou materiais infecto-contagiantes; gabinetes de autópsia, anatomia e anátomo-histopatologia (médicos, veterinários, enfermeiros, dentistas, técnicos de laboratório — código 2.1.3 do Anexo II).'),
            it(D2172, '3.0.1', 'Microorganismos e parasitas infecciosos vivos e suas toxinas', P2172, '25', 'Estabelecimentos de saúde com pacientes portadores de doenças infecto-contagiosas ou manuseio de materiais contaminados; animais infectados; laboratórios de autópsia, anatomia e anátomo-histologia; exumação; galerias, fossas e tanques de esgoto; biodigestores; coleta e industrialização do lixo.'),
            it(D3048, '3.0.1', 'Microorganismos e parasitas infecto-contagiosos vivos e suas toxinas', P3048, '25', 'a) trabalhos em estabelecimentos de saúde em contato com pacientes portadores de doenças infecto-contagiosas ou com manuseio de materiais contaminados; b) animais infectados para tratamento ou preparo de soro, vacinas e outros produtos; c) laboratórios de autópsia, de anatomia e anátomo-histologia; d) exumação de corpos e manipulação de resíduos de animais deteriorados; e) galerias, fossas e tanques de esgoto; f) esvaziamento de biodigestores; g) coleta e industrialização do lixo. (Exposição aos agentes citados unicamente nas atividades relacionadas.)'),
        ],
        'atv': r'\bpacientes?\b|\bhospita(l|is|lar)|ambulator|enfermar|\bsangue|secrec|excrec|fluidos? corpor|materia(l|is) biologic|amostras? biologic|infecto|infeccio|contaminad|perfurocortant|\bseringa|curativo|vacinar (animais|o rebanho|rebanhos|aves|bovinos|suinos|caes|pessoas|criancas)|aplicar vacinas?|postos? de vacinac|\bsoros?\b|autopsia|necrops|\bcadaver|\bexuma|sepultament|ossada|\bvisceras?\b|carcaca|\babate\b|abater|esgoto|\bfossas?\b|chorume|\blixo\b|residuos? (solidos?|urbanos?|hospitalar|de saude|organicos?|de servicos de saude)|coleta de residuos|biodigestor|estabulo|cavalarica|\bdejet|dejec|animais doentes|zoonose|microrganism|micro-organism|\bbacteri|\bvirus\b(?! de computador)',
        'neg': r'computador|informatica|antivirus|software',
        'tit': r'enfermeir|enfermagem|\bmedic[oa]\b|cirurgi|dentista|odontolog|saude bucal|veterinar|laboratorio|patolog|necrops|tanatopr|sepultador|coveiro|funerari|coletor de (lixo|residuos)|\bgari\b|varredor|catador de material|limpador de fossa|esgoto|magarefe|abatedor|tratador de animais|socorrista|ambulancia|maqueiro|biomedic|bioquimic|citotecn|instrumentador cirurgic|agente comunitario de saude|endemias|parteira|lavadeir',
    },
    # ------------------------------------------------------------------ QUÍMICOS
    {
        'id': 'poeiras', 'nome': 'Poeiras minerais (sílica, amianto, carvão, cimento)', 'grupo': 'Químico',
        'nr15': 'Anexo 12 (poeiras minerais: asbesto, manganês, sílica livre cristalizada) e Anexo 13 (carvão, silicatos)',
        'aval': 'Quantitativa (Anexo 12) e qualitativa (Anexo 13)',
        'crit': [
            'Anexo 12: limites de tolerância para asbesto, manganês e sílica livre cristalizada.',
            'Anexo 13 — CARVÃO: trabalho permanente no subsolo (corte, furação, desmonte, carregamento…) — grau máximo; demais atividades do subsolo — médio; superfície em operações a seco (britadores, peneiras, silos, correias) — mínimo. SILICATOS: poeira de silicatos no subsolo em minas e túneis; extração, trituração e moagem de talco; fabricação de material refratário — grau máximo. OPERAÇÕES DIVERSAS: fabricação e transporte de cal e cimento nas fases de grande exposição a poeiras — grau mínimo.',
        ],
        'dec': [
            it(D53, '1.2.10', 'Poeiras minerais nocivas', P53, '15/20/25', 'Sílica, carvão, cimento, asbestos e talco. I — subsolo, frentes de trabalho (15 anos); II — subsolo afastado das frentes (20); III — a céu aberto: corte, furação, desmonte, carregamento, britagem, classificação, silos, moagem, calcinação, ensacamento e outras (25).'),
            it(D83, '1.2.12', 'Sílica, silicatos, carvão, cimento e amianto', P83, '15/20/25', 'Extração de minérios; rochas amiantíferas; talco; jatos de areia; fabricação de cimento; fibrocimento e guarnições de freios; material refratário; mós e rebolos; sílica na indústria de vidros e cerâmica; amianto; pedreiras; túneis.'),
            it(D3048, '1.0.18', 'Sílica livre', P3048, '25', 'a) extração de minérios a céu aberto; b) beneficiamento de produtos minerais com sílica livre cristalizada; c) jatos de areia; d) materiais refratários; e) mós, rebolos, pós e pastas para polimento; f) vidros e cerâmicas; g) construção de túneis; h) desbaste e corte a seco de materiais contendo sílica.'),
            it(D3048, '1.0.2', 'Asbestos', P3048, '20', 'a) extração e manipulação de rochas amiantíferas; b) guarnições para freios, embreagens e materiais isolantes contendo asbestos; c) fibrocimento; d) mistura, cardagem, fiação e tecelagem de fibras de asbestos.'),
            it(D3048, '1.0.7', 'Carvão mineral e seus derivados', P3048, '25', 'a) extração, fabricação, beneficiamento e utilização de carvão mineral, piche, alcatrão, betume e breu; b) óleos minerais e parafinas; c) antraceno e negro de fumo; d) produção de coque.'),
        ],
        'atv': r'silica|quartzo|\bareia\b|jato de areia|jateamento|pedreira|britag|\brochas?\b|granito|marmore|\bcimento|amianto|asbest|fibrocimento|\btalco|refratari|ceramic|poeiras? minera|poeiras? (de )?(silica|cimento|carvao|rocha|pedra|marmore|granito|calcario)|carvao mineral|\bminas?\b|minerio|subsolo|\bdesmonte|cantaria|lapidac|\bcal\b|caulim|\bgesso|argila|\brebolo',
        'tit': r'mineir|minerac|britador|marmorist|graniteir|canteiro|jateador|ceramist|cavouqueiro|blaster|cabo de fogo|perfurador de rocha|forneiro de cal|calcinador|pedreiro|pedreira|lapidador|operador de (britador|moinho|peneira)',
    },
    {
        'id': 'hidrocarb', 'nome': 'Hidrocarbonetos, solventes, óleos e benzeno', 'grupo': 'Químico',
        'nr15': 'Anexo 13 (hidrocarbonetos e outros compostos de carbono), Anexo 13-A (benzeno) e Anexo 11 (limites de tolerância)',
        'aval': 'Qualitativa (Anexo 13) / quantitativa (Anexo 11)',
        'crit': [
            'Anexo 13 — HIDROCARBONETOS: grau máximo — destilação do alcatrão da hulha e do petróleo; manipulação de alcatrão, breu, betume, antraceno, óleos minerais, óleo queimado, parafina ou outras substâncias cancerígenas afins; pintura a pistola com esmaltes, tintas, vernizes e solventes contendo hidrocarbonetos aromáticos. Grau médio — emprego de produtos com hidrocarbonetos aromáticos como solventes ou em limpeza de peças; fabricação de artigos de borracha; isocianatos; limpeza de peças ou motores com óleo diesel sob pressão; pintura a pincel com solvente aromático; entre outros.',
            'Anexo 13-A — Benzeno.',
        ],
        'dec': [
            it(D53, '1.2.11', 'Tóxicos orgânicos', P53, '25', 'Trabalhos permanentes expostos às poeiras, gases, vapores, neblinas e fumos de derivados do carbono… cloreto de metila, tetracloreto de carbono, tricloroetileno, clorofórmio, bromureto de metila, nitrobenzeno, gasolina, álcoois, acetona, acetatos, pentano, metano, hexano, sulfureto de carbono etc.'),
            it(D83, '1.2.10', 'Hidrocarbonetos e outros compostos de carbono', P83, '25', 'Fabricação de benzol, toluol, xilol; inseticidas clorados; derivados halogenados; sulfeto de carbono; viscose; gás de iluminação; solventes para tintas, lacas e vernizes contendo benzol, toluol e xilol.'),
            it(D83, '1.2.11', 'Outros tóxicos, associação de agentes', P83, '25', '… Pintura a pistola — associação de solventes e hidrocarbonados e partículas suspensas; … solda elétrica e a oxiacetileno (fumos metálicos); indústrias têxteis: alvejadores, tintureiros, lavadores e estampadores a mão.'),
            it(D3048, '1.0.3', 'Benzeno e seus compostos tóxicos', P3048, '25', 'Produção e processamento de benzeno; sínteses orgânicas; extração de óleos vegetais e álcoois; d) utilização de produtos que contenham benzeno, como colas, tintas, vernizes, produtos gráficos e solventes; clorobenzenos; f) artefatos de borracha; g) fabricação e recauchutagem de pneumáticos.'),
            it(D3048, '1.0.17', 'Petróleo, xisto betuminoso, gás natural e seus derivados', P3048, '25', 'a) extração, processamento, beneficiamento e atividades de manutenção em unidades de extração, plantas petrolíferas e petroquímicas; b) beneficiamento e aplicação de misturas asfálticas contendo hidrocarbonetos policíclicos.'),
            it(D3048, '1.0.19', 'Outras substâncias químicas', P3048, '25', 'Grupo I (estireno, butadieno, n-hexano, TDI, aminas aromáticas…): borracha e pneus. Grupo II (…benzopireno, óxido de etileno, creosoto, estireno…): magenta, fibras sintéticas, sínteses químicas, borracha e espumas, plásticos, medicamentos, preservação da madeira com creosoto, esterilização de materiais cirúrgicos.'),
        ],
        'atv': r'solventes?|thinner|tolueno|xileno|benzeno|\btintas?\b|vernizes|\bverniz|esmaltes?\b|\blacas?\b|pintura a pistola|pistola de pintura|\bpistola\b.*\b(pint|tinta)|oleos? (mineral|minerais|lubrificantes?|queimados?|diesel)|\bgraxas?\b|lubrific|gasolina|diesel|querosene|petroleo|asfalt|betume|alcatrao|\bpiche|\bbreu\b|parafina|\bborracha|vulcaniz|\bpneus?\b|recauch|\bcolas?\b|adesivos? (de contato|industriais|quimicos)|resinas?|isociana|poliuretan|hidrocarbon|\bnafta\b|gas natural|\bglp\b|desengraxa|estireno|creosoto|\bacetona',
        'tit': r'pintor|frentista|borracheiro|recauchutador|vulcanizador|asfalt|impressor|serigraf|lubrificador|mecanico de (manutencao de )?(automove|veicul|motor)|refinaria|destilac|petroleo|plataforma|envernizador|laqueador',
    },
    {
        'id': 'metais', 'nome': 'Metais tóxicos e fumos metálicos', 'grupo': 'Químico',
        'nr15': 'Anexo 13 (arsênico, chumbo, cromo, mercúrio, operações diversas: cádmio, berílio, galvanoplastia) e Anexo 11/12 (manganês)',
        'aval': 'Qualitativa (Anexo 13) / quantitativa (Anexos 11 e 12)',
        'crit': [
            'Anexo 13: ARSÊNICO, CHUMBO, CROMO, MERCÚRIO (graus máximo, médio e mínimo conforme a operação); OPERAÇÕES DIVERSAS — grau máximo: cádmio e seus compostos (inclusive solda com cádmio), berílio, tálio…; grau médio: metalização a pistola; operações de galvanoplastia (douração, prateação, niquelagem, cromagem, zincagem, cobreagem, anodização de alumínio).',
        ],
        'dec': [
            it(D53, '1.2.1 a 1.2.9', 'Arsênico, berílio, cádmio, chumbo, cromo, fósforo, manganês, mercúrio, outros tóxicos inorgânicos', P53, '20/25', 'Ex.: 1.2.4 Chumbo — fundição, refino, moldagens, trefilação e laminação (20 anos); fabricação de baterias, acumuladores, tintas; soldagem com ligas de chumbo (25). 1.2.5 Cromo — tanagem de couros, cromagem eletrolítica. 1.2.8 Mercúrio — galvanoplastia, estanhagem. 1.2.9 Outros tóxicos inorgânicos — poeiras, gases, vapores, neblinas e fumos de outros metais.'),
            it(D83, '1.2.1 a 1.2.9', 'Arsênico, berílio, cádmio, chumbo, cromo, fósforo, manganês, mercúrio, ouro', P83, '25', 'Metalurgia e fabricação de compostos; fundição de ligas; solda com cádmio; acumuladores e baterias; tintas à base de chumbo; douração e estanhagem; redução, separação e fundição do ouro.'),
            it(D83, '1.2.11', 'Outros tóxicos, associação de agentes', P83, '25', 'Aplicação de revestimentos metálicos, eletroplastia: niquelagem, cromagem, douração, anodização de alumínio; solda elétrica e a oxiacetileno (fumos metálicos).'),
            it(D3048, '1.0.1, 1.0.4, 1.0.6, 1.0.8, 1.0.10, 1.0.14, 1.0.15, 1.0.16', 'Arsênio, berílio, cádmio, chumbo, cromo, manganês, mercúrio, níquel', P3048, '25', 'Ex.: chumbo — acumuladores, tintas, pintura a pistola com pigmentos de chumbo, soldagem com chumbo; cromo — revestimento eletrolítico, pintura com pigmentos de cromo, e) soldagem de aço inoxidável; manganês — f) utilização de eletrodos contendo manganês; níquel — niquelagem; cádmio — eletrodos de cádmio em soldas.'),
        ],
        'atv': r'chumbo|\bcromo\b|cromag|cromat|bicromat|cadmio|mercurio|amalgam|niquel|manganes|arseni|berilio|galvan|eletrodeposi|banhos? eletrolitic|zincag|estanhag|douracao|prateac|anodiz|acumuladores|baterias? (automotiva|eletrica|de chumbo|veicular|automotivas|eletricas)|fumos? metalic|\bfundi(cao|r)\b|\bsold(a|ar|agem)\b|curtume|tanagem|curtiment|metalizac',
        'tit': r'galvaniz|cromador|niquelador|soldador|fundidor|curtidor|bateria|ourives|dourador|anodiz|metalizador|operador de forno de fusao',
    },
    {
        'id': 'agrotox', 'nome': 'Agrotóxicos e defensivos', 'grupo': 'Químico',
        'nr15': 'Anexo 13 (fósforo: defensivos organofosforados; hidrocarbonetos: defensivos organoclorados e derivados do ácido carbônico; arsênico: parasiticidas, inseticidas e raticidas)',
        'aval': 'Qualitativa (Anexo 13)',
        'crit': [
            'Anexo 13 — FÓSFORO: fabricação de defensivos fosforados e organofosforados (grau máximo); emprego de defensivos organofosforados (grau médio). HIDROCARBONETOS: emprego de defensivos organoclorados (DDT, DDD, metoxicloro, BHC) e de defensivos derivados do ácido carbônico (grau médio). ARSÊNICO: emprego de parasiticidas, inseticidas e raticidas à base de compostos de arsênico (grau médio).',
        ],
        'dec': [
            it(D53, '1.2.6', 'Fósforo', P53, '20/25', 'III — Emprego de líquidos, pastas, pós e gases a base de fósforo branco para destruição de ratos e parasitos (25 anos).'),
            it(D83, '1.2.6 e 1.2.10', 'Fósforo; hidrocarbonetos', P83, '25', 'Fabricação e aplicação de produtos fosforados e organofosforados, inseticidas, parasiticidas e raticidas; fabricação e aplicação de inseticidas clorados e de inseticidas e fungicidas derivados do ácido carbônico.'),
            it(D3048, '1.0.12', 'Fósforo e seus compostos tóxicos', P3048, '25', 'b) fabricação e aplicação de produtos fosforados e organofosforados (sínteses orgânicas, fertilizantes e praguicidas).'),
            it(D3048, '1.0.9', 'Cloro e seus compostos tóxicos', P3048, '25', 'a) fabricação e emprego de defensivos organoclorados.'),
        ],
        'atv': r'agrotox|\bdefensivos?\b|pesticid|praguicid|inseticid|herbicid|fungicid|raticid|parasiticid|desinset|dedetiz|desratiz|pulveriz|fumiga|fitossanit|controle de pragas|organofosf|organoclor|capina quimica|\bveneno',
        'tit': r'aplicador de (agrotoxico|defensivo)|dedetizador|controlador de pragas|pulverizador|desinsetizador|fumigador|endemias|operador de maquinas agricolas',
    },
    {
        'id': 'quim_outros', 'nome': 'Outros agentes químicos (ácidos, álcalis, gases)', 'grupo': 'Químico',
        'nr15': 'Anexo 11 (limites de tolerância) e Anexo 13 (operações diversas)',
        'aval': 'Quantitativa (Anexo 11) / qualitativa (Anexo 13)',
        'crit': [
            'Anexo 13 — OPERAÇÕES DIVERSAS (grau médio): fabricação e manipulação de ácido oxálico, nítrico, sulfúrico, bromídrico, fosfórico, pícrico; fabricação e manuseio de álcalis cáusticos; trabalhos na extração de sal (salinas); trabalho de retirada, raspagem a seco e queima de pinturas; entre outros.',
        ],
        'dec': [
            it(D53, '1.2.9', 'Outros tóxicos inorgânicos', P53, '25', 'Trabalhos permanentes expostos às poeiras, gases, vapores, neblinas e fumos de outros metais, metaloides, halogênios e seus eletrólitos tóxicos — ácidos, bases e sais.'),
            it(D83, '1.2.11', 'Outros tóxicos, associação de agentes', P83, '25', 'Fabricação de flúor e ácido fluorídrico, cloro e ácido clorídrico e bromo e ácido bromídrico; galerias e tanques de esgoto (monóxido de carbono, metano, gás sulfídrico); indústrias têxteis: alvejadores, tintureiros, lavadores e estampadores a mão.'),
            it(D3048, '1.0.5, 1.0.9, 1.0.11, 1.0.13, 1.0.19', 'Bromo, cloro, dissulfeto de carbono, iodo, outras substâncias', P3048, '25', 'Fabricação e emprego de bromo, iodo, cloro e compostos (cloreto de vinil, PCB, clorofórmio…); dissulfeto de carbono (viscose); outras substâncias — sínteses químicas, plásticos, medicamentos, esterilização de materiais cirúrgicos (óxido de etileno).'),
        ],
        'atv': r'\bacidos?\b|soda caustica|alcalis?|hipoclorito|\bcloro\b|amonia|formol|formaldeid|oxido de etileno|reagentes?|produtos? quimic|substancias? quimic|gases? toxic|vapores? toxic|anilina|corantes?|\bfluor\b|fluoret|fluorid|\bbromo\b|\biodo\b|cianeto|alvejant|\bdecapag',
        'tit': r'\bquimic|laboratorista|tratamento de (agua|efluentes?)|alvejador|tintureir|operador de (processos|reator|planta|central) quimic|galvaniz|decapador',
    },
    # ------------------------------------------------------------------ ASSOCIAÇÃO
    {
        'id': 'subsolo', 'nome': 'Mineração subterrânea (associação de agentes)', 'grupo': 'Associação',
        'nr15': 'Anexo 13 (carvão e silicatos no subsolo) e Anexo 12',
        'aval': 'Qualitativa / quantitativa',
        'crit': ['Trabalho permanente no subsolo de minas: associação de agentes físicos, químicos e biológicos, com tempo reduzido de aposentadoria (15 ou 20 anos).'],
        'dec': [
            it(D53, '1.2.10', 'Poeiras minerais nocivas', P53, '15/20', 'I — Trabalhos permanentes no subsolo em operações de corte, furação, desmonte e carregamento nas frentes de trabalho (15 anos). II — Trabalhos permanentes em locais de subsolo afastados das frentes de trabalho, galerias, rampas, poços, depósitos etc. (20 anos).'),
            it(D83II, '2.3.1 / 2.3.2', 'Mineiros de subsolo', CAT, '15/20', 'Perfuradores de rochas, cortadores de rochas, carregadores, britadores, cavouqueiros e choqueiros (frente de trabalho, 15 anos); motoristas, carregadores, condutores de vagonetas, blasters, eletricistas, engatadores, bombeiros, madeireiros e outros com atribuições permanentes em minas de subsolo (20 anos).'),
            it(D3048, '4.0.1', 'Físicos, químicos e biológicos', P3048, '20', 'a) mineração subterrânea cujas atividades sejam exercidas afastadas das frentes de produção.'),
            it(D3048, '4.0.2', 'Físicos, químicos e biológicos', P3048, '15', 'a) trabalhos em atividades permanentes no subsolo de minerações subterrâneas em frente de produção.'),
        ],
        'atv': r'subsolo|minas? subterranea|minerac(ao|oes) subterranea|galerias? subterranea|frente de lavra|lavra subterranea|\bescoramento de mina',
        'tit': r'mineiro|subsolo|blaster|cabo de fogo|escorador de minas|operador de (mina|maquinas? de mina)',
    },
    # ------------------------------------------------------------------ FORA DA NR-15
    {
        'id': 'eletric', 'nome': 'Eletricidade (periculosidade)', 'grupo': 'Periculosidade',
        'nr15': 'Não é anexo da NR-15: periculosidade (NR-16, Anexo 4, e NR-10)',
        'aval': 'Periculosidade (não insalubridade)',
        'crit': [
            'A eletricidade gera adicional de periculosidade (NR-16), não de insalubridade.',
            'Para tempo especial: consta do Decreto 53.831/64 (tensão superior a 250 volts). Não consta dos Decretos 2.172/97 e 3.048/99; o reconhecimento após 05/03/1997 se apoia na jurisprudência (STJ, Tema 534: rol de agentes exemplificativo).',
        ],
        'dec': [
            it(D53, '1.1.8', 'Eletricidade', P53, '25', 'Trabalhos permanentes em instalações ou equipamentos elétricos com risco de acidentes — Eletricistas, cabistas, montadores e outros. (serviços expostos a tensão superior a 250 volts)'),
        ],
        'atv': r'alta tensao|media tensao|energizad|linha viva|redes? eletricas?|redes de distribuicao|subestac|sistema eletrico de potencia|instalacoes eletricas|cabine primaria|tensao eletrica|baixa tensao|tensoes eletricas|eletricidade',
        'tit': r'eletricista|eletrotecnic|cabista|instalador de linhas|linhas? de transmissao|redes? de energia|subestacao|sistema eletrico',
    },
]

# ---------------------------------------------------------------------------
# CATEGORIA PROFISSIONAL (até 28/04/1995) — procura só nos títulos e sinônimos
# 'neg' (opcional) exclui pelo título principal; sem 'neg' vale CAT_NEG; 'neg': '' desliga.
# ---------------------------------------------------------------------------
CAT_NEG = r'^(diretor|gerente|pesquisador|supervisor|comerciante|tecnologo|instrutor|economista|chefe|engenheiro|professor|mestre|tecnico|desenhista|inspetor|coordenador|analista|consultor)'

CATEGORIAS = [
    # Decreto 53.831/64 — Quadro Anexo, código 2.0.0
    {'d': D53, 'c': '2.1.1', 'n': 'Engenharia', 't': '25', 'x': 'Engenheiros de Construção Civil, de minas, de metalurgia, eletricistas', 'r': r'engenheiro (civil|de minas|metalurg|eletricista)', 'neg': ''},
    {'d': D53, 'c': '2.1.2', 'n': 'Química', 't': '25', 'x': 'Químicos, Toxicologistas, podologistas.', 'r': r'^quimic|\bquimico (industrial|toxicolog)|toxicolog|podolog', 'neg': r'^(diretor|gerente|engenheiro|professor|pesquisador)'},
    {'d': D53, 'c': '2.1.3', 'n': 'Medicina, Odontologia, Enfermagem', 't': '25', 'x': 'Médicos, dentistas, enfermeiros', 'r': r'^medic[oa]\b|dentista|^enfermeir', 'neg': r'^(diretor|gerente|engenheiro|professor|pesquisador)'},
    {'d': D53, 'c': '2.1.4', 'n': 'Magistério (penoso)', 't': '25', 'x': 'Professores', 'r': r'^professor', 'neg': r'^(treinador|diretor|gerente|instrutor)', 'obs': 'Atenção: o enquadramento do magistério foi alterado pela EC 18/1981 (aposentadoria própria do professor).'},
    {'d': D53, 'c': '2.2.1', 'n': 'Agricultura', 't': '25', 'x': 'Trabalhadores na agropecuária', 'r': r'agropecuari|trabalhador (agricola|volante da agricultura|da (cultura|lavoura|pecuaria))|lavrador|\bagricultor|trabalhador na (cultura|pecuaria)', 'obs': 'O alcance de “trabalhadores na agropecuária” é controvertido na jurisprudência (agricultura e pecuária conjugadas, agroindústria etc.).'},
    {'d': D53, 'c': '2.2.2', 'n': 'Caça (perigoso)', 't': '25', 'x': 'Trabalhadores florestais, Caçadores', 'r': r'florestal|florestais|cacador|motosserrista|extrativista|seringueiro'},
    {'d': D53, 'c': '2.2.3', 'n': 'Pesca (perigoso)', 't': '25', 'x': 'Pescadores', 'r': r'pescador'},
    {'d': D53, 'c': '2.3.1', 'n': 'Escavações de subsolo — túneis', 't': '20', 'x': 'Trabalhadores em túneis e galerias', 'r': r'tunel|tuneis|galeria'},
    {'d': D53, 'c': '2.3.2', 'n': 'Escavações de superfície — poços', 't': '25', 'x': 'Trabalhadores em escavações a céu aberto', 'r': r'escavac|escavador|poceiro|cisterneiro|valeteiro'},
    {'d': D53, 'c': '2.3.3', 'n': 'Edifícios, barragens, pontes (perigoso)', 't': '25', 'x': 'Trabalhadores em edifícios, barragens, pontes, torres', 'r': r'pedreiro|armador de (ferragem|estrutura)|carpinteiro de obras|montador de estruturas|servente de obras|barragem|andaime|\bpontes\b', 'obs': 'A aplicação a pedreiros e serventes da construção civil é controvertida; a jurisprudência costuma exigir trabalho em edifícios, barragens, pontes ou torres.'},
    {'d': D53, 'c': '2.4.1', 'n': 'Transporte aéreo (perigoso)', 't': '25', 'x': 'Aeronautas, Aeroviários de serviços de pista e de oficinas, de manutenção, de conservação, de carga e descarga, de recepção e de despacho de aeronaves', 'r': r'piloto|comissari[oa] de (bordo|voo)|aeronauta|aeroviari|aeronave|despachante (de voo|operacional)|operador de equipamentos? (de rampa|aeroportuario)|mecanico de voo'},
    {'d': D53, 'c': '2.4.2', 'n': 'Transporte marítimo, fluvial e lacustre', 't': '25', 'x': 'Marítimos de convés de máquinas, de câmara e de saúde — Operários de construção e reparos navais', 'r': r'maritim|marinheiro|moco de conves|taifeiro|condutor maquinista|carpinteiro naval|naval|aquaviari|contramestre|\bpratico\b|embarcac|fluvial|fluviario', 'neg': r'^(praca|cabo|soldado|diretor|gerente|comerciante|engenheiro|supervisor|oficial|capitao|almirante|coordenador|inspetor|vistoriador|superintendente|cenograf|tecnico)'},
    {'d': D53, 'c': '2.4.3', 'n': 'Transporte ferroviário', 't': '25', 'x': 'Maquinistas, Guarda-freios, trabalhadores da via permanente.', 'r': r'maquinista de (trem|locomotiva)|maquinista\b.*(ferrov|metro)|guarda-freios|via permanente|conservador de via|manobrador (de trem|ferrov)|trabalhador de linha ferrea|auxiliar de maquinista', 'neg': r'cinema|teatro|espetacul|fluvial|textil|^(diretor|gerente|engenheiro|tecnico)'},
    {'d': D53, 'c': '2.4.4', 'n': 'Transporte rodoviário (penoso)', 't': '25', 'x': 'Motorneiros e condutores de bondes; Motoristas e cobradores de ônibus; Motoristas e ajudantes de caminhão', 'r': r'motorista de (onibus|caminhao|carreta|transporte coletivo|veiculos? de carga|furgao|cargas?)|cobrador|motorneiro|condutor de bonde|ajudante de (motorista|caminhao)|caminhoneiro|carreteiro'},
    {'d': D53, 'c': '2.4.5', 'n': 'Telegrafia, telefonia, radiocomunicação', 't': '25', 'x': 'Telegrafistas, telefonistas, rádio operadores de telecomunicações', 'r': r'telegrafista|telefonista|radiotelegraf|radioperador|radio-?operador|operador de radio(comunicac|telefon|telegraf)?\b', 'neg': r'recepcionista|carteiro|^(supervisor|diretor|gerente)'},
    {'d': D53, 'c': '2.5.1', 'n': 'Lavanderia e tinturaria', 't': '25', 'x': 'Lavadores, passadores, calandristas, tintureiros', 'r': r'lavadeir|lavador de (roupa|artefatos)|passador(eira)? de roupa|passadeir|calandrist|tintureir|lavanderia'},
    {'d': D53, 'c': '2.5.2', 'n': 'Fundição, cozimento, laminação, trefilação, moldagem', 't': '25', 'x': 'Trabalhadores nas indústrias metalúrgicas, de vidro, de cerâmica e de plásticos — soldadores, laminadores, moldadores, trefiladores, forjadores', 'r': r'soldador|laminador|moldador|trefilador|forjador|fundidor', 'neg': r'gesseiro|modelista|afiador|^(diretor|gerente|engenheiro|tecnico|mestre|supervisor|inspetor)'},
    {'d': D53, 'c': '2.5.3', 'n': 'Soldagem, galvanização, caldeiraria', 't': '25', 'x': 'Trabalhadores nas indústrias metalúrgicas, de vidro, de cerâmica e de plásticos — fundidores, galvanizadores, chapeadores, caldeireiros', 'r': r'fundidor|galvaniz|chapeador|caldeireir|soldador'},
    {'d': D53, 'c': '2.5.4', 'n': 'Pintura', 't': '25', 'x': 'Pintores de Pistola', 'r': r'pintor', 'neg': r'artista|tingidor|^(diretor|gerente|professor|mestre|supervisor)', 'obs': 'O código fala em pintores a pistola: confirmar o uso de pistola.'},
    {'d': D53, 'c': '2.5.5', 'n': 'Indústria gráfica', 't': '25', 'x': 'Trabalhadores permanentes nas indústrias poligráficas: Linotipistas, monotipistas, tipógrafos, impressores, margeadores, montadores, compositores, pautadores, gravadores, granitadores, galvanotipistas, fresadores, titulistas.', 'r': r'linotip|monotip|tipograf|impressor|margeador|pautador|galvanotip|titulista|\bgrafic|fotogravad|clicher|encadern'},
    {'d': D53, 'c': '2.5.6', 'n': 'Estiva e armazenagem (perigoso)', 't': '25', 'x': 'Estivadores, Arrumadores, Trab. Capatazia, Consertadores, Conferentes.', 'r': r'estivador|arrumador|capatazia|conferente de carga|portuari|trabalhador de bloco|consertador de carga', 'neg': r'domestic|camareir|hotel|repositor|^(diretor|gerente|chefe|supervisor)'},
    {'d': D53, 'c': '2.5.7', 'n': 'Extinção de fogo, guarda (perigoso)', 't': '25', 'x': 'Bombeiros, Investigadores, Guardas.', 'r': r'bombeiro|investigador|guarda\b|guarda-(civil|municipal|noturno|portuario|florestal|patrimonial)|vigilante|vigia\b', 'neg': r'encanador|hidraulic|instalador|roupeir|guarda-livros|guarda-roupa', 'obs': 'Súmula 26 da TNU: a atividade de vigilante equipara-se à de guarda (item 2.5.7).'},
    # Decreto 83.080/79 — Anexo II
    {'d': D83II, 'c': '2.1.1', 'n': 'Engenharia', 't': '25', 'x': 'Engenheiros-químicos. Engenheiros-metalúrgicos. Engenheiros de minas.', 'r': r'engenheiro (quimico|metalurg|de minas)', 'neg': ''},
    {'d': D83II, 'c': '2.1.2', 'n': 'Química-radioatividade', 't': '25', 'x': 'Químicos-industriais. Químicos-toxicologistas. Técnicos em laboratórios de análises. Técnicos em laboratórios químicos. Técnicos de radioatividade.', 'r': r'^quimic|toxicolog|tecnico (em|de) laboratorio|laboratorista|tecnico em quimica|radioativ', 'neg': r'^(diretor|gerente|engenheiro|professor|pesquisador)|desportiv'},
    {'d': D83II, 'c': '2.1.3', 'n': 'Medicina, odontologia, farmácia e bioquímica, enfermagem, veterinária', 't': '25', 'x': 'Médicos, médicos-anatomopatologistas, toxicologistas, laboratoristas, radiologistas; técnicos de raios X; técnicos de laboratório de anatomopatologia/histopatologia; farmacêuticos-toxicologistas e bioquímicos; técnicos de necropsia; técnicos de anatomia; dentistas, enfermeiros e médicos-veterinários (expostos aos agentes do código 1.3.0 do Anexo I).', 'r': r'^medic[oa]\b|tecnico (em|de) (radiologia|raios?)|radiolog|farmaceutico|bioquimic|necrops|anatomia|dentista|^enfermeir|veterinar|patolog|histolog', 'neg': r'^(diretor|gerente|engenheiro|professor|pesquisador|biologo)|fotograf'},
    {'d': D83II, 'c': '2.2.1', 'n': 'Pesca', 't': '25', 'x': 'Pescadores', 'r': r'pescador'},
    {'d': D83II, 'c': '2.3.1', 'n': 'Mineiros de subsolo (frente de trabalho)', 't': '15', 'x': 'Perfuradores de rochas, cortadores de rochas, carregadores, britadores, cavouqueiros e choqueiros.', 'r': r'mineiro|perfurador de rocha|cortador de rocha|cavouqueiro|choqueiro'},
    {'d': D83II, 'c': '2.3.2', 'n': 'Subsolo afastado das frentes', 't': '20', 'x': 'Motoristas, carregadores, condutores de vagonetas, blasters, eletricistas, engatadores, bombeiros, madeireiros e outros com atribuições permanentes em minas de subsolo.', 'r': r'mineiro|subsolo|blaster|cabo de fogo|vagoneta'},
    {'d': D83II, 'c': '2.3.3', 'n': 'Mineiros de superfície', 't': '25', 'x': 'Perfuradores e cortadores de rochas, carregadores, operadores de escavadeiras, motoreiros, condutores de vagonetas, britadores, blasters e outros com atribuições permanentes de extração em minas ou depósitos minerais na superfície.', 'r': r'mineiro|minerac|garimpeiro|britador|blaster|cabo de fogo|perfurador de rocha|extracao mineral'},
    {'d': D83II, 'c': '2.3.4', 'n': 'Pedreiras, túneis, galerias', 't': '25', 'x': 'Perfuradores, cavouqueiros, canteiros, encarregados do fogo (blasters) e operadores de pás mecânicas.', 'r': r'cavouqueiro|canteiro|blaster|cabo de fogo|pedreira|perfurador|operador de pa (carregadeira|mecanica)'},
    {'d': D83II, 'c': '2.3.5', 'n': 'Extração de petróleo', 't': '25', 'x': 'Trabalhadores ocupados em caráter permanente na perfuração de poços petrolíferos e na extração de petróleo.', 'r': r'petroleo|sondador|plataformista|torrista|sonda\b|plataforma de petroleo|operador de producao', 'neg': r'quimic|inspetor|^(diretor|gerente|engenheiro|tecnico|tecnologo|supervisor|professor|pesquisador)'},
    {'d': D83II, 'c': '2.4.1', 'n': 'Transporte ferroviário', 't': '25', 'x': 'Maquinista de máquinas acionadas a lenha ou a carvão. Foguista.', 'r': r'maquinista de (trem|locomotiva)|foguista', 'neg': r'fluvial|cinema|teatro'},
    {'d': D83II, 'c': '2.4.2', 'n': 'Transporte urbano e rodoviário', 't': '25', 'x': 'Motorista de ônibus e de caminhões de cargas (ocupados em caráter permanente).', 'r': r'motorista de (onibus|caminhao|carreta|transporte coletivo|veiculos? de carga|cargas?)|caminhoneiro|carreteiro'},
    {'d': D83II, 'c': '2.4.3', 'n': 'Transporte aéreo', 't': '25', 'x': 'Aeronautas.', 'r': r'piloto|aeronauta|comissari[oa] de (bordo|voo)|mecanico de voo|copiloto'},
    {'d': D83II, 'c': '2.4.4', 'n': 'Transporte marítimo', 't': '25', 'x': 'Foguistas. Trabalhadores em casa de máquinas.', 'r': r'foguista|condutor maquinista|marinheiro de maquinas|maquinas? (de|da) embarcac|motorista de embarcac|moco de maquinas'},
    {'d': D83II, 'c': '2.4.5', 'n': 'Transporte manual de carga na área portuária', 't': '25', 'x': 'Estivadores; arrumadores e ensacadores; operadores de carga e descarga nos portos.', 'r': r'estivador|arrumador|ensacador|portuari|capatazia', 'neg': r'domestic|camareir|hotel|repositor|^(diretor|gerente|chefe|supervisor)'},
    {'d': D83II, 'c': '2.5.1', 'n': 'Indústrias metalúrgicas e mecânicas', 't': '25', 'x': '(Aciarias, fundições, laminações) forneiros, mãos de forno, fundidores, soldadores, lingoteiros, tenazeiros, caçambeiros…; rebarbadores, esmerilhadores, marteleteiros de rebarbação; operadores de pontes rolantes com metal liquefeito; operadores nos fornos de recozimento ou de têmpera.', 'r': r'forneir|fundidor|soldador|lingot|tenazeiro|cacambeiro|rebarbador|esmerilhador|marteleteiro de rebarb|laminador|ponte rolante|temperador|recozedor|vazador|operador de forno|aciaria', 'neg': r'alimentac|funerari|gesseiro|padeir|pizza|cozinh|^(diretor|gerente|engenheiro|tecnico|tecnologo|supervisor|mestre|inspetor)'},
    {'d': D83II, 'c': '2.5.2', 'n': 'Ferrarias, estamparias de metal a quente e caldeiraria', 't': '25', 'x': 'Ferreiros, marteleteiros, forjadores, estampadores, caldeireiros e prensadores; operadores de forno de recozimento, têmpera, cementação; operadores de pontes rolantes ou talha elétrica.', 'r': r'ferreiro|marteleteiro|forjador|estampador|caldeireir|prensador|cementador|ponte rolante|talha eletrica|forneir|temperador|recozedor', 'neg': r'concreto|armador|alimentac|perfuradora|padeir|cozinh|^(diretor|gerente|engenheiro|tecnico|supervisor|mestre|inspetor)'},
    {'d': D83II, 'c': '2.5.3', 'n': 'Operações diversas', 't': '25', 'x': 'Operadores de máquinas pneumáticas; rebitadores com marteletes pneumáticos; cortadores de chapa a oxiacetileno; esmerilhadores; soldadores (solda elétrica e a oxiacetileno); operadores de jatos de areia; pintores a pistola; foguistas.', 'r': r'maquinas? pneumatica|rebitador|oxicort|esmerilhador|soldador|\bjatista|jateador|pintor|foguista', 'neg': r'artista|tingidor|garimpeiro|hidrojat|^(diretor|gerente|professor|mestre|supervisor|engenheiro|tecnico)'},
    {'d': D83II, 'c': '2.5.4', 'n': 'Revestimentos metálicos e eletroplastia', 't': '25', 'x': 'Galvanizadores, niqueladores, cromadores, cobreadores, estanhadores, douradores e profissionais em trabalhos de exposição permanente nos locais.', 'r': r'galvaniz|niquelador|cromador|cobreador|estanhador|dourador|anodiz', 'neg': r'encadern|^(mestre|supervisor|tecnico)'},
    {'d': D83II, 'c': '2.5.5', 'n': 'Fabricação de vidros e cristais', 't': '25', 'x': 'Vidreiros, operadores de forno, forneiros, sopradores de vidros e cristais; operadores de máquinas de fabricação de vidro plano…', 'r': r'vidreir|soprador|\(vidros\)|vidro plano|fabricacao de vidro|forno de vidro|cristais', 'neg': r'limpador|lavador|vidraceiro|^(tecnico|diretor|gerente|engenheiro)'},
    {'d': D83II, 'c': '2.5.6', 'n': 'Fabricação de tintas, esmaltes e vernizes', 't': '25', 'x': 'Trituradores, moedores, misturadores, preparadores, envasilhadores e outros nos recintos de fabricação.', 'r': r'fabricacao de tintas|resinas e vernizes|preparador de tinta|misturador de tinta'},
    {'d': D83II, 'c': '2.5.7', 'n': 'Preparação de couros', 't': '25', 'x': 'Caleadores de couros. Curtidores de couros. Trabalhadores em tanagem de couros.', 'r': r'curtidor|caleador|curtume|curtimento|tanagem|descarnador|enxugador de couro|preparacao (do|de) couro|rebaixador de couro|classificador de couro'},
    {'d': D83II, 'c': '2.5.8', 'n': 'Indústria gráfica e editorial', 't': '25', 'x': 'Monotipistas, linotipistas, fundidores de monotipo/linotipo/estereotipia, eletrotipistas, estereotipistas, galvanotipistas, titulistas, compositores, chapistas, tipógrafos, paginadores, impressores, litógrafos e fotogravadores.', 'r': r'monotip|linotip|tipograf|impressor|estereotip|eletrotip|galvanotip|titulista|paginador|litograf|fotogravad|\bgrafic'},
]


# ===========================================================================
# NORMAS ADMINISTRATIVAS DO INSS E JURISPRUDÊNCIA
# ---------------------------------------------------------------------------
# 'adm' = como o INSS decide (IN PRES/INSS 128/2022 e Portaria DIRBEN/INSS 991/2022,
#         Livro II), em redação vigente consultada em dez/2026.
# 'jur' = teses e precedentes judiciais. Cada item tem 'k' (tipo) e 'al' (alerta):
#     amp = amplia em relação ao INSS (o INSS não aplica: exige ação judicial)
#     res = restringe / afasta o enquadramento
#     vin = tese vinculante já incorporada pelo INSS
#     con = controvertida ou em evolução
# A IN 77/2015 foi revogada pela IN 128/2022. Parte do procedimento está na Portaria 991
# (ex.: o art. 285 da IN 128 foi revogado pela IN 170/2024).
# Revisado em dez/2026 por subagente com a base iurisprudencia (TNU e normas do INSS).
# ===========================================================================
IN128 = 'IN PRES/INSS 128/2022'
P991 = 'Portaria DIRBEN/INSS 991/2022'


def adm(fonte, txt):
    return {'f': fonte, 'x': txt}


def jur(fonte, txt, k='amp', al=''):
    return {'f': fonte, 'x': txt, 'k': k, 'al': al}


ALERTA = {
    'amp': 'Ampliação judicial: o INSS não a aplica na via administrativa. Exige ação judicial e prova do caso concreto.',
    'res': 'Entendimento restritivo: pode afastar o enquadramento.',
    'vin': 'Tese vinculante, já incorporada pelas normas do INSS.',
    'con': 'Matéria controvertida ou em evolução: confira a jurisprudência atual do tribunal competente.',
}

_ART301 = adm(IN128 + ', art. 301', 'Para as atividades com exposição aos agentes prejudiciais à saúde frio, eletricidade, radiações não ionizantes e umidade, o enquadramento somente será possível até 5 de março de 1997.')
_TEMA534 = jur('STJ, Tema 534 (REsp 1.306.113/SC)', 'As normas regulamentadoras que relacionam agentes e atividades nocivos são exemplificativas: pode ser especial o trabalho que a técnica médica e a legislação correlata considerem prejudicial, desde que permanente, não ocasional nem intermitente.', 'amp',
                'O INSS não reconhece este agente após 05/03/1997 (IN 128, art. 301). Exige perícia ou laudo que demonstre a nocividade.')
_QUIM_ADM = [
    adm(IN128 + ', art. 297', 'Agentes químicos e poeiras minerais do Anexo IV: I – até 05/03/1997, análise qualitativa, por presunção de exposição (código 1.0.0 dos Decretos 53.831/64 e 83.080/79); II – a partir de 06/03/1997, Anexo IV do Decreto 2.172/97 ou do 3.048/99, avaliados conforme os Anexos 11, 12, 13 e 13-A da NR-15; III – a partir de 01/01/2004, metodologias das NHO-02, 03, 04 e 07 da FUNDACENTRO (facultativas desde 19/11/2003).'),
    adm(IN128 + ', art. 287 § 4º', 'As atividades do Anexo IV são exaustivas, ressalvadas as relacionadas exclusivamente a agentes químicos, que são exemplificativas, desde que relacionadas a agente do Anexo IV. Ou seja: para agente químico, a atividade pode não estar listada.'),
    adm(IN128 + ', art. 298', 'Cancerígenos (LINACH, Grupo 1, com registro CAS e constantes do Anexo IV): avaliação qualitativa para períodos a partir de 08/10/2014; e, para períodos a partir de 01/07/2020, considera-se a possibilidade de eliminação da nocividade pelas medidas de controle.'),
]
_QUIM_JUR = [
    jur('TNU, Tema 170', 'A redação do art. 68, § 4º, do Decreto 3.048/99 dada pelo Decreto 8.123/2013 pode ser aplicada a períodos anteriores a ele, com (1) desnecessidade de avaliação quantitativa e (2) ausência de descaracterização pelo EPI, para agentes reconhecidamente cancerígenos.', 'amp',
        'Diverge do INSS (IN 128, art. 298: só a partir de 08/10/2014). Vale apenas para agentes do Grupo 1 da LINACH: a TNU recusou a aplicação a agentes de outros grupos (estireno, Grupo 2B; chumbo). Exige habitualidade e permanência (PUIL 5016689-44.2022.4.04.7201). Para períodos a partir de 01/07/2020, o EPI pode eliminar a nocividade (Decreto 10.410/2020; IN 128, art. 298 § 2º).'),
    jur('TNU, Tema 298 (ex.: PUIL 5005290-97.2022.4.04.7207)', 'Após 05/03/1997, a menção genérica a “hidrocarbonetos”, “óleos e graxas” no PPP não basta: é preciso identificar o agente químico do Anexo IV.', 'res'),
    jur('TNU, PUIL 5012678-57.2022.4.04.7108 (2026)', 'Agente com limite de tolerância no Anexo 11 da NR-15 (ex.: tolueno) exige avaliação quantitativa, mesmo com exposição cutânea; a análise qualitativa do Anexo 13 não basta.', 'res'),
]

EXTRA = {
    'ruido': {
        'adm': [
            adm(IN128 + ', art. 292', 'Enquadramento quando a exposição for: superior a 80 dB(A) até 05/03/1997; superior a 90 dB(A) de 06/03/1997 a 18/11/2003; superior a 85 dB(A) de 19/11/2003 a 31/12/2003 (NEN facultativo); e, a partir de 01/01/2004, NEN acima de 85 dB(A), conforme a NHO-01 da FUNDACENTRO e os limites do Anexo 1 da NR-15. O formulário deve trazer o valor resultante da medição.'),
            adm(IN128 + ', art. 292 § 1º', 'Sem menção expressa ao NEN, aceita-se a menção à NHO-01 se a documentação indicar que a medição se refere a uma jornada diária de 8 horas.'),
            adm(IN128 + ', art. 292 § 2º', 'Até 02/12/1998, com valores múltiplos para um mesmo período: enquadra se todos estiverem acima do limite; não enquadra se todos estiverem abaixo; havendo valores acima e abaixo, o caso vai à Perícia Médica Federal (com histograma ou memória de cálculo).'),
            adm(IN128 + ', art. 291 § 2º', 'Ruído acima do limite: a declaração de eficácia do EPI no PPP não descaracteriza o enquadramento.'),
        ],
        'jur': [
            jur('STF, Tema 555 (ARE 664.335)', 'O EPI eficaz afasta, em regra, a especialidade; mas, no ruído acima do limite de tolerância, a declaração de eficácia do EPI no PPP não descaracteriza o tempo especial.', 'vin'),
            jur('STJ, Tema 694 (REsp 1.398.260/PR)', 'Entre 06/03/1997 e 18/11/2003 o limite é de 90 dB; o limite de 85 dB do Decreto 4.882/2003 não retroage.', 'vin'),
            jur('STJ, Tema 1083', 'Com níveis variáveis de ruído, a exposição é aferida pelo NEN. Na falta dessa informação, deverá ser adotado o critério do nível máximo (pico) de ruído, desde que perícia técnica judicial comprove a habitualidade e a permanência da exposição.', 'amp',
                'O INSS exige NEN/NHO-01 (IN 128, art. 292). O critério do pico depende de perícia judicial.'),
            jur('TNU, Temas 174 e 317 (tese revista em 18/09/2025, PUIL 5000648-28.2020.4.02.5002)', 'Desde 19/11/2003, a medição deve seguir a NHO-01 da FUNDACENTRO ou a NR-15, refletindo toda a jornada, e o PPP deve indicar a técnica e a norma utilizadas. A menção à dose, dosímetro ou dosimetria no PPP não é suficiente: é necessária menção expressa às referidas normas.', 'res',
                'A TNU é aqui mais exigente que o INSS, que aceita a menção à NHO-01 com medição referida à jornada de 8 h (IN 128, art. 292 § 1º). A tese original do Tema 317 (2024), que presumia a observância pela menção à dosimetria, foi substituída.'),
        ],
    },
    'calor': {
        'adm': [
            adm(IN128 + ', art. 293, I', 'Em ambientes com fonte artificial de calor: a) até 05/03/1997, acima de 28 °C (Decreto 53.831/64, sem exigir IBUTG) ou nas atividades do Anexo II do Decreto 83.080/79, aplicando-se o enquadramento mais favorável; b) de 06/03/1997 a 18/11/2003, conforme o Anexo 3 da NR-15 (Quadros 1, 2 e 3: taxa metabólica e limites com descanso); c) de 01/01/2004 a 10/12/2019, limites do Anexo 3 anteriores à Portaria 1.359/2019, avaliados pela NHO-06.'),
            adm(IN128 + ', art. 293, II', 'A partir de 11/12/2019: em ambientes fechados ou com fonte artificial de calor, limites do Anexo 3 da NR-15 na redação da Portaria 1.359/2019, com avaliação pela NHO-06.'),
            adm(IN128 + ', art. 293, parágrafo único', 'Os períodos de descanso no próprio local de trabalho, previstos no Anexo 3 da NR-15, contam como tempo de serviço para todos os efeitos.'),
        ],
        'jur': [
            jur('TNU, PUIL 5002842-77.2022.4.03.6303 (2026)', 'É possível reconhecer a especialidade por calor de fontes naturais (sol) entre o Decreto 2.172/1997 e 08/12/2019, conforme precedentes da TNU; os autos voltaram à origem para adequação.', 'amp',
                'Para períodos até 10/12/2019, o INSS só enquadra com fonte artificial de calor (IN 128, art. 293, I); desde 11/12/2019 aceita ambientes fechados ou com fonte artificial (art. 293, II). É precedente em PUIL, não tema representativo. Exige medição de IBUTG acima do limite.'),
        ],
    },
    'frio': {
        'adm': [_ART301],
        'jur': [
            _TEMA534,
            jur('TNU, PUIL 5002624-53.2018.4.04.7114 (2023)', 'Locais com condições similares ao interior de câmaras frigoríficas, que exponham o segurado ao frio, podem caracterizar trabalho especial; o EPI só pode afastar a especialidade a partir de 03/12/1998 (MP 1.729/98).', 'amp',
                'O INSS não reconhece o frio após 05/03/1997 (IN 128, art. 301).'),
        ],
    },
    'umidade': {
        'adm': [_ART301],
        'jur': [_TEMA534,
                jur('TFR, Súmula 198', 'Atendidos os demais requisitos, é devida a aposentadoria especial se perícia judicial constata que a atividade é perigosa, insalubre ou penosa, mesmo não inscrita em regulamento.', 'amp',
                    'Após 05/03/1997, o reconhecimento da umidade depende de perícia e varia entre tribunais.')],
    },
    'rad_ion': {
        'adm': [
            adm(IN128 + ', art. 294', 'Radiações ionizantes: I – até 05/03/1997, de forma qualitativa, por presunção de exposição (código 1.0.0 dos Decretos 53.831/64 e 83.080/79); II – a partir de 06/03/1997, quando ultrapassados os limites do Anexo 5 da NR-15.'),
            adm(IN128 + ', art. 295', 'Raio-X em serviços de radiologia: metodologia da NHO-05 da FUNDACENTRO; demais casos: Resolução CNEN NE-3.01.'),
        ],
        'jur': [],
    },
    'rad_nion': {
        'adm': [_ART301],
        'jur': [
            jur('TNU, PUIL 0001480-08.2024.4.05.8306 (2026)', 'A radiação ultravioleta da luz solar no trabalho rural não caracteriza atividade especial: é agente natural sem previsão nas normas previdenciárias e trabalhistas (que tratam de fontes artificiais); a inclusão na LINACH (Grupo 1) é insuficiente e o Tema 534 do STJ não se aplica.', 'res'),
            _TEMA534,
        ],
    },
    'vibracao': {
        'adm': [
            adm(IN128 + ', art. 296', 'Vibrações localizadas ou de corpo inteiro: I – até 05/03/1997, qualitativa nas atividades do código 1.1.4 do Anexo I do Decreto 83.080/79, ou quantitativa em golpes por minuto (limite de 120/min) pelo código 1.1.5 do Decreto 53.831/64; II – a partir de 06/03/1997, limites das normas ISO 2.631 e ISO/DIS 5.349; III – a partir de 13/08/2014, limites do Anexo 8 da NR-15, com as NHO-09 e NHO-10 da FUNDACENTRO (facultativas desde 10/09/2012).'),
        ],
        'jur': [],
    },
    'pressao': {
        'adm': [
            adm(IN128 + ', art. 300', 'Pressão atmosférica anormal: até 05/03/1997, código 1.1.7 do Decreto 53.831/64 ou 1.1.6 do Anexo I do 83.080/79; a partir de 06/03/1997, nas atividades do código 2.0.5 do Anexo IV.'),
        ],
        'jur': [],
    },
    'bio': {
        'adm': [
            adm(IN128 + ', art. 299, I', 'Até 05/03/1997: trabalhadores expostos ao contato com doentes ou materiais infecto-contagiantes, de assistência médica, odontológica, hospitalar ou outras atividades afins, podem ser enquadrados independentemente de a atividade ter sido exercida em estabelecimento de saúde (código 1.0.0 dos Decretos 53.831/64 e 83.080/79, considerando as atividades exemplificadas).'),
            adm(IN128 + ', art. 299, II', 'A partir de 06/03/1997, nos estabelecimentos de saúde, só se enquadram as atividades em contato com pacientes portadores de doenças infectocontagiosas ou com manuseio de materiais contaminados, considerando unicamente as atividades relacionadas no Anexo IV.'),
        ],
        'jur': [
            jur('TNU, Tema 205', 'a) para reconhecer tempo especial por agentes biológicos não é necessário exercer uma das atividades arroladas nos decretos, cujo rol é meramente exemplificativo; b) é necessário comprovar, em concreto, risco de exposição a microrganismos ou parasitas infectocontagiosos (ou suas toxinas) superior ao risco em geral, avaliando-se pela profissiografia se a exposição é indissociável da produção do bem ou da prestação do serviço.', 'amp',
                'Diverge do INSS, que após 05/03/1997 considera unicamente as atividades do Anexo IV (IN 128, art. 299, II).'),
            jur('TNU, Tema 211', 'Para aplicar o art. 57, § 3º, da Lei 8.213/91 a agentes biológicos, exige-se a probabilidade da exposição ocupacional, avaliando-se pela profissiografia o seu caráter indissociável da produção do bem ou da prestação do serviço, independentemente de tempo mínimo de exposição durante a jornada.', 'amp'),
            jur('TNU, Súmula 82', 'O código 1.3.2 do quadro anexo ao Decreto 53.831/64, além dos profissionais da área da saúde, contempla os trabalhadores que exercem atividades de serviços gerais em limpeza e higienização de ambientes hospitalares.', 'amp',
                'A TNU afasta a súmula para períodos posteriores à Lei 9.032/1995. E o Tema 238 exige prova da exposição (veja abaixo).'),
            jur('TNU, Tema 238', 'Para os trabalhadores de serviços gerais em limpeza e higienização de ambientes hospitalares, é exigível a prova de exposição aos agentes biológicos do código 1.3.2 do Decreto 53.831/64, por laudos técnicos e/ou formulários previdenciários; não se admite o reconhecimento por mero enquadramento de categoria profissional.', 'res'),
            jur('TNU, Tema 383 (PUIL 1004356-32.2019.4.01.3802)', 'Profissional de saúde em hospital: a informação de EPI eficaz no PPP não descaracteriza a especialidade quando ele (a) realiza ou auxilia procedimentos geradores de aerossol, (b) atua em urgência e emergência (CTI/UTI, pronto-socorro, centro cirúrgico) ou (c) atua em alas de doenças infectocontagiosas. Nos demais casos, a eficácia do EPI depende de impugnação específica.', 'amp',
                'A TNU não estende o Tema 383 aos trabalhadores de limpeza e higienização; para eles, a eficácia do EPI segue os Temas 213/TNU e 1090/STJ.'),
        ],
    },
    'poeiras': {'adm': _QUIM_ADM, 'jur': _QUIM_JUR},
    'hidrocarb': {'adm': _QUIM_ADM, 'jur': _QUIM_JUR},
    'metais': {'adm': _QUIM_ADM, 'jur': _QUIM_JUR},
    'agrotox': {'adm': _QUIM_ADM, 'jur': _QUIM_JUR},
    'quim_outros': {'adm': _QUIM_ADM, 'jur': _QUIM_JUR},
    'subsolo': {
        'adm': [
            adm(IN128 + ', art. 302', 'A associação de agentes só dá ensejo ao enquadramento nas atividades especificadas no código 4.0.0 do Anexo IV.'),
        ],
        'jur': [],
    },
    'eletric': {
        'adm': [_ART301],
        'jur': [
            jur('STJ, Tema 534 (REsp 1.306.113/SC)', 'O rol de agentes é exemplificativo: a eletricidade (tensão superior a 250 volts) pode caracterizar atividade especial após 05/03/1997, desde que o trabalho seja permanente, não ocasional nem intermitente.', 'con',
                'O INSS não reconhece a eletricidade após 05/03/1997 (IN 128, art. 301). Depois do Tema 1209 do STF (vigilante: periculosidade não é especial), há casos de periculosidade pós-1997 sobrestados na TNU (ex.: PUIL 0002794-50.2020.4.03.6312) e outros que seguem reconhecendo (PUIL 0001908-40.2022.4.05.8312).'),
            jur('TNU, PUIL 5006224-04.2018.4.02.5121 (2022)', 'Reconhece a especialidade por tensão superior a 250 V após o Decreto 2.172/1997 (teses 534/STJ e 159/TNU); a habitualidade e a permanência seguem o Tema 210 da TNU.', 'con',
                'A TNU também aplica os Temas 213/TNU e 1090/STJ à eletricidade: o EPI eficaz pode afastar a especialidade (PUIL 0002647-88.2015.4.01.3811).'),
            jur('TNU, PUIL 5012746-59.2021.4.04.7102 (2023)', 'A partir de 05/03/1997, a periculosidade só pode ser reconhecida com base em laudo técnico das condições ambientais do trabalho.', 'con',
                'É exigência de prova (laudo/LTCAT), não restrição ao enquadramento.'),
        ],
    },
}

for _a in AGENTES:
    _a.update(EXTRA.get(_a['id'], {'adm': [], 'jur': []}))

# ----------------------------------------------- regras gerais (todas as fichas)
GERAL = {
    'adm': [
        adm(IN128 + ', art. 286', 'O enquadramento depende de exposição efetiva durante trabalho permanente: não ocasional nem intermitente, com exposição indissociável da produção do bem ou da prestação do serviço. Para períodos até 28/04/1995, não se exige a permanência.'),
        adm(IN128 + ', art. 287 §§ 3º e 6º', 'Agentes não arrolados no Anexo IV do RPS não são considerados (nem se constarem da LINACH). Para períodos até 05/03/1997, valem os quadros dos Decretos 53.831/64 e 83.080/79, no que couber.'),
        adm(P991 + ', art. 297 § 4º (× IN 128, art. 287 § 4º)', 'A Portaria 991 diz que as atividades do Anexo IV “são exemplificativas, ressalvadas as disposições contrárias”, desde que a atividade não mencionada tenha relação com agente do Anexo IV. A IN 128 (art. 287 § 4º) diz que são exaustivas, salvo as relacionadas exclusivamente a agentes químicos. As duas normas do INSS divergem. Como a Portaria é norma procedimental subordinada à IN, o servidor tende a aplicar a IN: cite as duas.'),
        adm(IN128 + ', art. 287 § 5º', 'O exercício de funções de chefe, gerente, supervisor ou equivalente, e de servente, não impede o enquadramento se houver exposição a agentes químicos, físicos ou biológicos.'),
        adm(IN128 + ', arts. 290 e 291', 'O EPC que elimine ou neutralize a nocividade é considerado em demonstrações ambientais a partir de 14/10/1996. O EPI só é considerado a partir de 03/12/1998, e desde que comprovadamente elimine ou neutralize a nocividade e a empresa registre no PPP: a hierarquia das medidas de proteção, o funcionamento e o uso ininterrupto, a validade do CA, a periodicidade de troca e a higienização.'),
        adm(IN128 + ', art. 290, parágrafo único', 'A informação de EPC eficaz não é considerada quando o próprio documento registra o agente acima do limite de tolerância (avaliação quantitativa) ou agente de avaliação qualitativa, para o qual não há limite.'),
        adm(IN128 + ', art. 288', 'A avaliação ambiental segue as NHO da FUNDACENTRO e os limites de tolerância do Anexo IV do Decreto 3.048/99 ou, na falta deles, os da NR-15.'),
    ],
    'jur': [
        jur('TFR, Súmula 198', 'Atendidos os demais requisitos, é devida a aposentadoria especial se perícia judicial constata que a atividade é perigosa, insalubre ou penosa, mesmo não inscrita em regulamento.', 'amp',
            'Base da ampliação judicial para agentes e atividades fora dos quadros. O INSS não a aplica (IN 128, art. 287 § 3º).'),
        jur('STJ, Tema 534 (REsp 1.306.113/SC)', 'O rol de agentes e atividades nocivos dos regulamentos é exemplificativo; o trabalho pode ser especial se a técnica médica e a legislação correlata o considerarem prejudicial, desde que permanente, não ocasional nem intermitente.', 'amp'),
        jur('STF, Tema 555 (ARE 664.335)', 'O direito à aposentadoria especial pressupõe exposição efetiva a agente nocivo: o EPI realmente capaz de neutralizar a nocividade afasta o enquadramento, exceto no caso do ruído acima do limite.', 'vin'),
        jur('STJ, Tema 1090', 'I – A informação no PPP sobre a existência de EPI descaracteriza, em princípio, o tempo especial, ressalvadas as hipóteses excepcionais em que, mesmo diante da comprovada proteção, o direito à contagem especial é reconhecido. II – Incumbe ao autor o ônus de comprovar: (i) a ausência de adequação ao risco da atividade; (ii) a inexistência ou irregularidade do certificado de conformidade; (iii) o descumprimento das normas de manutenção, substituição e higienização; (iv) a ausência ou insuficiência de orientação e treinamento; ou (v) qualquer outro motivo capaz de conduzir à ineficácia do EPI. III – Havendo divergência ou dúvida sobre a real eficácia do EPI, a conclusão deve ser favorável ao autor.', 'res',
            'Repetitivo vinculante, em linha com o INSS quanto aos itens I e II; o item III favorece o segurado. Não se aplica ao ruído (STF, Tema 555).'),
        jur('TNU, Tema 213', 'I – A informação no PPP sobre a existência de EPI eficaz pode ser fundamentadamente desafiada pelo segurado perante a Justiça Federal, desde que exista impugnação específica do formulário na causa de pedir, com alegação motivada de: (i) ausência de adequação ao risco da atividade; (ii) inexistência ou irregularidade do certificado de conformidade; (iii) descumprimento das normas de manutenção, substituição e higienização; (iv) ausência ou insuficiência de orientação e treinamento sobre o uso adequado, guarda e conservação; ou (v) qualquer outro motivo capaz de conduzir à ineficácia do EPI.', 'res',
            'O item II da tese não foi conferido aqui. Não impõe perícia judicial por mera impugnação (PUIL 0006545-61.2019.4.03.6318). Hoje se lê em conjunto com o Tema 1090 do STJ.'),
        jur('TNU, Tema 208 (ex.: PUIL 1001362-98.2019.4.01.3812)', 'O PPP precisa indicar o responsável técnico pelos registros ambientais no período. Sem isso, só se supre com LTCAT ou documento equivalente, acompanhado de declaração do empregador de que o ambiente não se alterou (laudo extemporâneo).', 'res',
            'Derruba muitos PPPs: confira o campo do responsável técnico antes de qualquer outra análise.'),
    ],
}

# ------------------------------------------- ajustes de precisão dos agentes (revisão de dez/2026)
# TIT_NEG: títulos/sinônimos que não geram indício pelo nome (o indício pelas atividades continua).
TIT_NEG = r'^(professor|pesquisador|diretor|gerente|comerciante|monitor|desenvolvedor|instrutor)'

def _ag(i, atv=None, tit=None, neg=None, tneg=None, sub=()):
    a = next(x for x in AGENTES if x['id'] == i)
    for campo, old, new in sub:
        assert old in a[campo], (i, old)
        a[campo] = a[campo].replace(old, new)
    if atv: a['atv'] += '|' + atv
    if tit: a['tit'] += '|' + tit
    if neg: a['neg'] = (a['neg'] + '|' if a.get('neg') else '') + neg
    if tneg: a['tneg'] = tneg

_ag('umidade', sub=[('atv', r'\bmangue', r'\bmangues?\b')])
_ag('calor', sub=[('atv', r'vazamento d[oe]', r'vazamento d[oe] (metal|aco|gusa|ferro|vidro)')],
    neg=r'estufas? (de|para) (secagem de vidrarias|laboratorio|esterilizac)')
# cozinha: a CBO descreve o fogão/forno pelo verbo ("métodos de cocção", "cozinhar", "fritar", "assar", "grelhar");
# fica de fora o controle de processo industrial
_ag('calor', atv=r'\bcoccao|\bcozinhar alimentos|\bfritar\b|\bassar\b|\bgrelhar\b',
    neg=r'indice de coccao|processos de triturac')
# copa e salão: aquecer e finalizar alimentos, réchaud, flambar, esterilizar utensílios (copeiro de hospital, garçom, lanchonete)
_ag('calor', atv=r'aquecer alimentos|ponto de cozimento|rechaud|flambar|esterilizar instrumentos')
# "sorvete" não indica exposição ao frio (preparar sorvete em lanchonete, vender sorvete)
_ag('frio', sub=[('atv', r'resfriad|resfriament|tunel', r'camaras? de resfriamento|tunel'),
                 ('atv', r'|\bgelo\b|', r'|fabricacao de gelo|'),
                 ('atv', r'|refrigerac|refrigerad|', r'|'),
                 ('atv', r'|\bsorvete', r'')],
    tit=r'desossador|magarefe|abatedor|\bfrigorifico', tneg=r'madeira|florestal|\(comercio')
_ag('hidrocarb', sub=[('atv', r'|\bgraxas?\b|lubrific|', r'|'), ('atv', r'|\bpneus?\b|', r'|'),
                      ('tit', r'|impressor|', r'|\bimpressor(?!a)|'),
                      ('tit', r'|plataforma|', r'|plataforma (de petroleo|maritima)|plataformista|')],
    tneg=r'refinador de sal|refino de sal')
_ag('metais', sub=[('tit', r'|bateria|', r'|baterias? (de chumbo|automotiva)|acumulador|'),
                   ('tit', r'|dourador|', r'|')])
_ag('rad_ion', sub=[('tit', r'operador de reator', r'operador de reator nuclear')])
_ag('rad_nion', neg=r'solda (eletronica|branda|de estanho)|estanho')
_ag('eletric', tneg=r'eletricista de instalacoes \((aeronaves|embarcacoes|veiculos)|diesel|eletricista de automove|autoeletric')
_ag('bio', sub=[('atv', r'\blixo\b', r'(coleta|coletar|recolh\w*|aterro|triagem) (de |do )?lixo|lixo (urbano|hospitalar|contaminado|domiciliar)'),
                ('atv', r'carcaca', r'carcacas? (de animais|bovin|suin|de aves)'),
                ('atv', r'\bsoros?\b', r'\bsoros?\b(?! do leite)')])
_ag('ruido', sub=[('atv', r'\bcompressor', r'compressores? de ar|\bcompressor (pneumatic|de ar)')])
_ag('agrotox', sub=[('atv', r'\bveneno', r'\bveneno(?!s? de (cobra|serpente|animais|aranha|escorpi))'),
                    ('tit', r'|pulverizador|', r'|pulverizador(?! de metal)|')])
_ag('poeiras', sub=[('tit', r'|canteiro|', r'|^canteiro|')])
_ag('subsolo', tit=r'minas de carvao|perfuradora \(minas')
_ag('quim_outros', tneg=r'dependen\w* quimic|^perito|distribuidor')

# ---------------------------------------- categoria profissional: regras gerais
CAT_GERAL = {
    'adm': [
        adm(P991 + ', art. 298', 'Até 28/04/1995, são especiais as atividades do “Quadro das Atividades Passíveis de Enquadramento por Categoria Profissional” (Anexo III da Portaria), baseado no Decreto 53.831/64 (código 2.0.0) e no Anexo II do Decreto 83.080/79. Não se exige permanência (§ 1º). Valem também outras normas que determinem enquadramento por atividade (§ 2º). “Não será admitido enquadramento por categoria profissional por analogia” (§ 3º).'),
        adm(P991 + ', arts. 299 e 300, III', 'Prova da função (empregado): CTPS com a função expressa, literal e idêntica à dos anexos (observadas as alterações de função); ficha ou livro de registro de empregado; ou formulário/PPP. Se as anotações forem insuficientes, exige-se o formulário (§ 2º). Com empresa extinta, cabe Justificação Administrativa (§ 3º). Não cabe enquadramento por analogia, assemelhação, aproximação ou identificação fática de atribuições. O EPI não interfere e não se exige permanência.'),
        adm(P991 + ', art. 300, IV', 'A CTPS deve ser contemporânea, fidedigna e sem rasuras. Não é cabível o enquadramento com base em anotação extemporânea, ainda que advinda de decisão judicial (alínea b).'),
        adm(P991 + ', art. 300, I, c, e II', 'Não é cabível enquadrar só com os dados do CNIS (códigos CBO e limitações cadastrais). Deve-se verificar a atividade do empregador (CNAE no CNIS) para confirmar que a função está ligada a ela.'),
        adm(P991 + ', art. 303', 'Auxiliar ou ajudante de atividade do Anexo III, até 28/04/1995, tem a atividade reconhecida se comprovar o exercício nas mesmas condições e no mesmo ambiente de trabalho do profissional abrangido (nesse caso, exige-se o formulário, art. 299 § 1º). Não se admite quando a atividade exige formação específica (§ 2º).'),
    ],
    'jur': [
        jur('TNU, Tema 198', 'No período anterior à Lei 9.032/95, é possível enquadrar por analogia ocupação não listada nos decretos, desde que se demonstre, pela profissiografia, que ela era exercida nas mesmas condições de nocividade da categoria paradigma.', 'amp',
            'Diverge do INSS, que veda a analogia (Portaria 991, art. 298 § 3º). A TNU rejeita a equiparação abstrata, só pela CTPS (ex.: serralheiro × soldador; ajudante de torneiro).'),
    ],
}


# ---------------------------------- complementos por item de categoria profissional
def _cat(dec, cod):
    for c in CATEGORIAS:
        if c['d'] == dec and c['c'] == cod:
            return c
    raise KeyError((dec, cod))


# ------------------------------------------- ajustes de precisão (revisão de dez/2026)
# O 'neg' vale também para o sinônimo que casou; cláusulas "(exceto …)" são removidas antes do casamento.
def _rx(dec, cod, r=None, neg=None, add=None, addneg=None):
    c = _cat(dec, cod)
    if r is not None: c['r'] = r
    if add: c['r'] += '|' + add
    if neg is not None: c['neg'] = neg
    if addneg: c['neg'] = c.get('neg', CAT_NEG) + '|' + addneg

_AER = (r'\bpiloto (de aeronaves?|de aviao|comercial|agricola|de ensaios|de helicoptero|de linha aerea|privado)|copiloto'
        r'|comissari[oa] de (bordo|voo)(?! no transporte maritimo)|aeronauta|mecanico de voo')
_AERNEG = r'nao tripulad|remotamente|\brov\b|competic|fluvial|metro|motorista|automobil'
_rx(D53, '2.4.1', r=_AER + r'|aeroviari|aeronave|despachante (de voo|operacional)|operador de equipamentos? (de rampa|aeroportuario)', addneg=_AERNEG)
_rx(D83II, '2.4.3', r=_AER, addneg=_AERNEG)
_rx(D53, '2.4.2',
    r=r'maritim|marinheiro|moco de (conves|maquinas)|taifeiro|condutor maquinista|condutor de maquinas|carpinteiro naval|naval|aquaviari'
      r'|contramestre de cabotagem|\bpratico de|embarcac|fluvial|fluviario|marinha mercante|cabotagem|longo curso|eletricista de bordo|maquinista de embarcac',
    neg=r'^(praca|cabo|soldado|diretor|gerente|comerciante|engenheiro|supervisor|oficial( general)? da marinha$|almirante|coordenador|inspetor|vistoriador'
        r'|superintendente|cenograf|tecnico|desenhista|professor|mestre \(|contramestre de (acabamento|fiacao|malharia|tecelagem))|velas|pescador|pesca|registro|contratos')
_rx(D83II, '2.4.4', add=r'condutor de maquinas|oficial (superior |de )?(de )?maquinas|maquinista de embarcac|auxiliar de maquinas', neg=r'^(diretor|gerente|engenheiro|professor|instrutor|tecnico)')
_rx(D53, '2.4.4',
    r=r'motorista de (onibus|caminhao|carreta|transporte coletivo|veiculos? de carga|furgao|cargas?|trolebus)|cobrador de (onibus|transportes? coletivos?|bonde)'
      r'|motorneiro|condutor de bonde|ajudante de (motorista|caminhao)|caminhoneiro|carreteiro|trolebus')
_PORT = r'estivador|arrumador(?! de caminh)|capatazia|trabalhador portuario|conferente portuario|trabalhador de bloco|bloqueiro|consertador de carga'
_PNEG = r'domestic|camareir|hotel|repositor|^(diretor|gerente|chefe|supervisor|guarda|vigilante|vigia)'
_rx(D53, '2.5.6', r=_PORT + r'|conferente de carga', neg=_PNEG)
_rx(D83II, '2.4.5', r=_PORT + r'|ensacador', neg=_PNEG + r'|^embalador')
_rx(D53, '2.5.7',
    r=r'bombeiro(?! de posto)|investigador de policia|\binvestigador$|\bguarda\b(?!-vidas| de endemias)|guarda-(civil|municipal|noturno|portuario|florestal|patrimonial)|vigilante(?! de saude)|\bvigia\b(?! da proa)',
    addneg=r'^supervisor|particular|detetive|^(agente de combate|visitador)')
_rx(D53, '2.5.1', r=r'lavadeir|lavador de (roupa|artefatos)|passador(eira)? de roupa|^passadeir|calandrista(?! de (borracha|papel))|tintureir|lavanderia', addneg=r'\bla\b|compensado|tapete')
_MET_NEG = (r'embalador|vinheta|massas|madeira|grafic|chapeu|parafina|corpos de prova|padaria|paes|malte|\bsal\b|olaria|incinerac'
            r'|tecido|placa|couro|sacos|frutas|sementes|caminh')
for _d, _k in ((D53, '2.5.2'), (D53, '2.5.3'), (D83II, '2.5.1'), (D83II, '2.5.2')):
    _rx(_d, _k, addneg=_MET_NEG)
_rx(D83II, '2.5.1', r=_cat(D83II, '2.5.1')['r'].replace('esmerilhador', r'esmerilh?ador') + r'|rebarbador de metal')
_rx(D83II, '2.5.3', r=_cat(D83II, '2.5.3')['r'].replace('esmerilhador', r'esmerilh?ador') + r'|jato (de areia|abrasivo|de granalha)')
_rx(D83II, '2.5.5', add=r'\bvidros?\b', addneg=r'optic|garraf|fotograf|vitrin|espelh|cantineiro|decorador|gravador|serigraf|abrasivos|^supervisor')
_rx(D53, '2.5.5', r=_cat(D53, '2.5.5')['r'].replace('impressor', r'\bimpressor(?!a)'), addneg=r'copiadora|reparador|escritorio')
_rx(D83II, '2.5.8', addneg=r'copiadora|reparador|escritorio')
_rx(D83II, '2.3.5', r=r'petroleo|sondador|plataformista|torrista|sonda\b|plataforma de petroleo', addneg=r'exceto de petroleo|minerio|alcool|ferroviari')
_rx(D83II, '2.3.4', r=r'cavouqueiro|canteiro|blaster|cabo de fogo|pedreira|perfurador(?! de cart)|operador de pa (carregadeira|mecanica)', addneg=r'cartoes|jacquard')
_rx(D83II, '2.3.3', add=r'\(minas e pedreiras\)|\(minas\)')
_rx(D83II, '2.3.1', add=r'extracao continua')
_rx(D83II, '2.5.7', add=r'estirador de couro|rachador de couro', addneg=r'matadouro|carne|^mecanico|^quimico')
_rx(D83II, '2.1.2', addneg=r'fotograf|filmes|eletronic|optic|fotonica')
_rx(D53, '2.2.1', add=r'trabalhador (de|da) (pecuaria|caprinocultura|ovinocultura|avicultura|suinocultura|bovinocultura|bubalinocultura|apicultura)|tratador de animais|caseiro \(agricultura\)')


_ENF = r'|^(auxiliar|atendente|ajudante) de enfermagem|^tecnico (de|em) enfermagem'
for _d in (D53, D83II):
    _c = _cat(_d, '2.1.3')
    _c['r'] += _ENF
    _c['adm'] = [adm(P991 + ', art. 303 § 1º', 'Enfermagem: o auxiliar e o técnico de enfermagem estão dispensados de comprovar o exercício nas mesmas condições e no mesmo ambiente do enfermeiro; o atendente e o ajudante de enfermagem devem comprovar.')]

_cat(D53, '2.1.4')['adm'] = [adm(P991 + ', art. 310', 'A partir da EC 18/1981 (30/06/1981), não se converte o tempo de magistério, salvo se o segurado implementou todas as condições até 29/06/1981.')]

_c = _cat(D53, '2.2.1')
_c['adm'] = [adm(P991 + ', arts. 308 e 309', 'O trabalhador rural na agropecuária, amparado pelo RGPS, pode ser enquadrado no código 2.2.1 até 28/04/1995. O período do FUNRURAL (LC 11/1971) até 24/07/1991 não é especial: o enquadramento é permitido de 25/07/1991 a 28/04/1995.')]
_c['jur'] = [jur('STJ, PUIL 452/PE', '“Trabalhadores na agropecuária” (item 2.2.1) são os que exercem atividade agrícola e pecuária de forma conjugada; o empregado rural da lavoura da cana-de-açúcar (ou só da agricultura, ou só da pecuária) não se enquadra.', 'res',
                 'Seguido pela TNU (ex.: PUIL 5000645-70.2024.4.04.7106, 2026).')]

_cat(D53, '2.3.3')['jur'] = [jur('TNU, PUIL 0511086-94.2019.4.05.8300 (2021)', 'Para pedreiro ou servente na construção civil, a TNU exige prova do trabalho em edifícios, barragens, pontes ou torres; a simples anotação na CTPS não basta.', 'res')]

_cat(D53, '2.4.5')['adm'] = [adm(P991 + ', art. 304', 'A telefonista de qualquer tipo de estabelecimento pode ser enquadrada no código 2.4.5 até 28/04/1995, desde que a atividade seja não ocasional nem intermitente. Com 25 anos exclusivamente como telefonista até 13/10/1996, cabe aposentadoria especial.')]

_c = _cat(D53, '2.5.7')
_c.pop('obs', None)
_c['adm'] = [
    adm(P991 + ', arts. 305 e 306', 'Guarda, vigia ou vigilante: enquadramento no código 2.5.7 até 28/04/1995, se a atividade for não ocasional nem intermitente. Entende-se como vigilante o empregado contratado para segurança patrimonial com uso de arma de fogo, ou por empresa especializada de segurança, vigilância e transporte de valores. Se a CTPS não indicar que trabalhava armado, exige-se o PPP ou outro formulário.'),
    adm(P991 + ', arts. 300, III, e, e 307', 'Não se enquadra o vigilante sem comprovação de uso de arma de fogo (salvo “vigilante armado” expresso na CTPS), nem o vigilante contribuinte individual.'),
]
_c['jur'] = [
    jur('STF, Tema 1209', '“A atividade de vigilante, com ou sem o uso de arma de fogo, não se caracteriza como especial, para fins de concessão da aposentadoria de que trata o art. 201, § 1º, da Constituição.”', 'res',
        'Superou o Tema 1031 do STJ (que admitia a especialidade após 1995). A TNU já readequa os processos (PUIL 0000001-46.2017.4.90.0000, 2026). Não há definição clara da TNU sobre o alcance do Tema 1209 para o período até 28/04/1995 (categoria profissional).'),
    jur('TNU, Súmula 26', 'A atividade de vigilante enquadra-se como especial, equiparando-se à de guarda, elencada no item 2.5.7 do Anexo III do Decreto 53.831/64.', 'con',
        'O INSS também enquadra o vigilante no 2.5.7 até 28/04/1995 (Portaria 991, art. 305), mas só com prova do uso de arma de fogo. O alcance do Tema 1209 do STF sobre esse período ainda não está definido.'),
    jur('TNU, Tema 282', 'A atividade de vigia ou de vigilante é especial por equiparação à de guarda (código 2.5.7 do Decreto 53.831/64) até a Lei 9.032/1995, independentemente do uso de arma de fogo, desde que haja comprovação da equiparação das condições de trabalho, por qualquer meio de prova.', 'con',
        'O INSS exige a prova do uso de arma de fogo (Portaria 991, arts. 300, III, e, e 306). Verifique o impacto do Tema 1209 do STF.'),
]

# -------------------------- equiparações só jurisprudenciais (com alerta próprio)
JD = 'Jurisprudência'
CATEGORIAS += [
    {'d': JD, 'c': '2.4.4 / 2.4.2', 'n': 'Tratorista (equiparado a motorista de caminhão)', 't': '25',
     'x': 'TNU, Súmula 70: “A atividade de tratorista pode ser equiparada à de motorista de caminhão para fins de reconhecimento de atividade especial mediante enquadramento por categoria profissional.”',
     'r': r'tratorista|operador de trator|motorista de trator', 'neg': r'^(diretor|gerente|supervisor|instrutor)',
     'j': 'amp', 'al': 'Equiparação judicial: o INSS veda a analogia (Portaria 991, art. 298 § 3º). Pelo Tema 198 da TNU, a equivalência com o motorista de caminhão deve ser demonstrada pela profissiografia.'},
    {'d': JD, 'c': '2.4.4 / 2.4.2', 'n': 'Operador de máquinas pesadas (equiparação a motorista de veículos pesados)', 't': '25',
     'x': 'TNU, PUIL 0505581-72.2021.4.05.8100 (2023): operador de pá carregadeira equiparado, por analogia, a motorista de máquinas pesadas (caminhão, tratorista, empilhadeira, retroescavadeira), códigos 2.4.4 do Decreto 53.831/64 e 2.4.2 do Anexo II do 83.080/79.',
     'r': r'operador de (pa carregadeira|retroescavadeira|escavadeira|empilhadeira|motoniveladora|trator de esteira|maquinas? de terraplenagem|maquinas? rodoviarias|rolo compactador)',
     'neg': r'^(diretor|gerente|supervisor|instrutor)',
     'j': 'con', 'al': 'Precedente isolado, sem tese fixada. A TNU já negou a equiparação de operador de empilhadeira sem prova de trabalho nas mesmas condições (PUIL 1075731-31.2021.4.01.3800, 2026). O INSS não admite.'},
    {'d': JD, 'c': '1.3.2 (53.831)', 'n': 'Limpeza e higienização em ambiente hospitalar', 't': '25',
     'x': 'TNU, Súmula 82: “O código 1.3.2 do quadro anexo ao Decreto n.º 53.831/64, além dos profissionais da área da saúde, contempla os trabalhadores que exercem atividades de serviços gerais em limpeza e higienização de ambientes hospitalares.”',
     'r': r'faxineir|auxiliar de (limpeza|servicos gerais)|servente de limpeza|higienizador|trabalhador (de|da|dos|nos) servicos de limpeza|agente de higienizacao',
     'neg': r'^(diretor|gerente|supervisor|instrutor)|domestic|retalhador|acougue|confeccao|areas publicas|veicul|automov|piscina|vidro|fachada|caldeira|maquina|industria|tanque|esgoto',
     'j': 'con', 'al': 'Só em ambiente hospitalar. Pelo Tema 238 da TNU, exige prova da exposição por laudo ou formulário, não basta a categoria; e a TNU afasta a súmula após 28/04/1995 (aplicam-se os Temas 205 e 211). O INSS não aplica a súmula.'},
]
