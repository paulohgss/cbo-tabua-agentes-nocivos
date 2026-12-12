# CBO · Tábua de conversão e agentes nocivos

Consulta **offline** da Classificação Brasileira de Ocupações (CBO 2002), com:

- a estrutura completa da CBO: grande grupo, subgrupo principal, subgrupo, família, ocupação, sinônimos e perfil ocupacional (atividades);
- a **tábua de conversão CBO 94 → CBO 2002**, nas duas versões oficiais ("público geral" e "usuário médio", esta com os códigos residuais terminados em 90);
- uma camada de **triagem de agentes nocivos**: indícios de exposição a ruído, calor, frio, umidade, radiações, vibração, pressão, agentes biológicos, poeiras minerais, hidrocarbonetos, metais, agrotóxicos, outros químicos, subsolo e eletricidade, com a base legal (NR-15 e Decretos 53.831/64, 83.080/79, 2.172/97 e 3.048/99);
- a correspondência das ocupações com o **enquadramento por categoria profissional** (até 28/04/1995);
- as **normas administrativas do INSS** (IN PRES/INSS 128/2022 e Portaria DIRBEN/INSS 991/2022) e a **jurisprudência** (STF, STJ, TNU) que amplia ou restringe cada enquadramento, cada item com um alerta.

Tudo cabe num único arquivo HTML, que abre no navegador sem internet e sem instalar nada.

**Use online:** https://paulohgss.github.io/cbo-tabua-agentes-nocivos/

![Ficha de ocupação com a categoria profissional, as normas do INSS e a jurisprudência](docs/img/04-categoria-jurisprudencia.png)

> **Aviso importante.** A triagem aponta situações que **merecem investigação**. Ela **não** é enquadramento. A correspondência é feita por palavras dos títulos, sinônimos e atividades da CBO. A exposição efetiva depende de prova (PPP, LTCAT, laudo, perícia) e das regras de cada época. O INSS não aceita o código CBO do CNIS, sozinho, como prova da função (Portaria 991, art. 300, I, c). Confira sempre o texto integral das normas e dos precedentes antes de citá-los. Este projeto não é assessoria jurídica.

## Como usar

- **Online:** acesse https://paulohgss.github.io/cbo-tabua-agentes-nocivos/
- **Offline:** baixe o arquivo [`cbo.html`](cbo.html) (botão *Download raw file* no GitHub) ou clone o repositório e abra o arquivo no navegador (Chrome, Edge, Firefox).

Na página você pode:

- **buscar** por código (`7152-05`, `7152`, `X4010`) ou por nome e sinônimo, sem se preocupar com acentos;
- **navegar** pela hierarquia da CBO;
- **converter** códigos da CBO 94 para a CBO 2002;
- ver os **indícios de agentes nocivos** de cada ocupação, com o nível (forte, moderado, fraco) e as atividades que geraram o indício;
- ver a **categoria profissional** correspondente, as regras do INSS e a jurisprudência de cada item;
- **imprimir** a ficha de uma ocupação;
- deixar **agentes de IA** consultarem a página por [WebMCP](#ferramentas-para-agentes-de-ia-webmcp).

### Telas

| | |
|---|---|
| ![Início](docs/img/01-inicio.png) Início | ![Busca e ficha](docs/img/02-ocupacao-busca.png) Busca e ficha da ocupação |
| ![Indícios](docs/img/03-indicios-agentes.png) Indícios de agentes nocivos | ![Ruído](docs/img/05-agente-ruido.png) Página de um agente |
| ![Categorias](docs/img/06-categorias.png) Categoria profissional | ![Conversão](docs/img/07-conversao.png) Tábua CBO 94 → 2002 |
| ![Tema escuro](docs/img/08-tema-escuro.png) Tema escuro | ![Celular](docs/img/09-celular.png) Celular |

## Ferramentas para agentes de IA (WebMCP)

A página registra ferramentas [WebMCP](https://webmachinelearning.github.io/webmcp/). Com elas, um agente de IA no navegador consulta a CBO diretamente, sem raspar a tela. Todas são **somente leitura**, usam os dados já carregados na página e devolvem JSON com o aviso de que triagem não é enquadramento.

| Ferramenta | O que faz |
|---|---|
| `buscar_ocupacao` | Busca por código ou nome/sinônimo |
| `obter_ocupacao` | Devolve a ficha: hierarquia, sinônimos, atividades do perfil e códigos CBO 94 de origem |
| `converter_cbo94` | Converte CBO 94 → CBO 2002 (ou o inverso, se receber 6 dígitos) |
| `indicios_agentes_nocivos` | Devolve a triagem de agentes da ocupação ou família, com base legal, normas do INSS e jurisprudência |
| `categoria_profissional` | Devolve os itens dos decretos (até 28/04/1995), os alertas e a ressalva do art. 303 |
| `listar_agentes_nocivos` | Lista os agentes ou as ocupações com indício de um agente |

**Para testar no Chrome:**

1. Ative `chrome://flags/#enable-webmcp-testing` e reinicie o navegador.
2. Abra https://paulohgss.github.io/cbo-tabua-agentes-nocivos/ (a API exige página segura, https).
3. Use um agente ou extensão compatível com WebMCP.

O WebMCP é um padrão **experimental**, ainda em rascunho no W3C. A página procura a API primeiro em `document.modelContext` e depois em `navigator.modelContext`. Em navegadores sem suporte, nada é registrado e a página funciona normalmente.

## Como regerar o HTML

Requisito: Python 3.10 ou mais recente, sem dependências externas.

```bash
python gerar_html.py
```

No Windows, se o console reclamar de acentos:

```bash
set PYTHONIOENCODING=utf-8   # cmd
$env:PYTHONIOENCODING="utf-8"  # PowerShell
```

O script lê os CSVs, aplica as regras de `agentes.py`, injeta os dados em `template.html` e grava `cbo.html`.

## Estrutura do repositório

| Caminho | O que é |
|---|---|
| `ESTRUTURA CBO/` | CSVs oficiais da CBO 2002 (latin1, separador `;`) |
| `TABUA-CONVERSAO-CBO/` | Tábua CBO 94 → CBO 2002, versão "público geral" |
| `USUARIO MEDIO/` | Tábua com os códigos residuais terminados em 90 |
| `agentes.py` | Agentes nocivos, padrões de busca, base legal, categorias profissionais, normas do INSS e jurisprudência |
| `gerar_html.py` | Lê os dados, faz a correspondência e gera o HTML |
| `template.html` | Interface (HTML, CSS e JavaScript, sem bibliotecas externas) |
| `cbo.html` | Resultado final, pronto para abrir |
| `nr-15-anexo-03.pdf` | NR-15, Anexo 3 (calor), para referência |

## Como funciona a triagem

O texto é normalizado (sem acentos, em minúsculas) e comparado com expressões regulares definidas em `agentes.py`:

- `atv`: termos procurados nas **atividades** do perfil ocupacional (por família);
- `tit`: termos procurados no **título e nos sinônimos** da ocupação;
- `neg`: exclusões, para evitar falsos positivos.

Os níveis são:

| Nível | Critério |
|---|---|
| **Forte** | título ou sinônimo típico, ou 3 ou mais atividades |
| **Moderado** | 2 atividades |
| **Fraco** | 1 atividade (oculto por padrão) |

Na categoria profissional, cláusulas como "(exceto …)" são ignoradas. As exclusões valem também para o sinônimo que casou. Auxiliares e ajudantes são marcados conforme o art. 303 da Portaria 991:

- **"art. 303"**: o INSS exige prova das mesmas condições e do mesmo ambiente do profissional.
- **"art. 303 § 2º"**: o INSS não admite, quando a profissão exige formação específica.

**Limite conhecido.** As atividades da CBO vêm agregadas por família. Uma ocupação pode herdar atividades de outras ocupações da mesma família, o que infla alguns indícios.

## Legenda da jurisprudência

| Selo | Significado |
|---|---|
| **INSS** | Norma administrativa: como a autarquia decide |
| **Ampliação judicial** | Tese mais favorável que o INSS; o INSS não a aplica |
| **Restrição** | Tese que limita o reconhecimento |
| **Vinculante** | Tese obrigatória, já seguida pelo INSS |
| **Controvertido** | Divergência entre tribunais, ou tese em revisão |

## Fontes

- CBO 2002 e tábuas de conversão: Ministério do Trabalho e Emprego (dados públicos).
- NR-15: Ministério do Trabalho e Emprego.
- Decretos 53.831/64, 83.080/79, 2.172/97 e 3.048/99.
- IN PRES/INSS 128/2022 e Portaria DIRBEN/INSS 991/2022 (Livro II das Normas Procedimentais).
- Precedentes do STF, STJ e TNU, conferidos em dez/2026.

## Contribuindo

Correções de padrões, novos precedentes, normas atualizadas e melhorias de interface são bem-vindos. Veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

O código está sob a licença [MIT](LICENSE). Os dados da CBO e os textos normativos são públicos e pertencem às respectivas fontes oficiais.
