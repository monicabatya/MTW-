# CLAUDE.md — Regras de Ingestão e Manutenção da Wiki

## Visão Geral

Este repositório é uma **wiki pessoal de pesquisa** (Markdown + wikilinks) voltada para Direito, políticas públicas e temas acadêmicos correlatos. O fluxo de trabalho é:

1. O usuário coloca arquivos-fonte na pasta `raw/`.
2. O assistente ingere cada arquivo seguindo as regras abaixo.
3. O resultado é uma rede interligada de páginas em `wiki/`.

---

## Estrutura de Pastas

```
raw/                        # Fontes brutas (PDFs, textos, recortes)
wiki/
  sources/                  # Uma página por fonte ingerida
  entities/                 # Pessoas, órgãos, organizações
  concepts/                 # Conceitos teóricos e termos-chave
  legislation/              # Leis, decretos, normas, regulamentos
  jurisprudence/            # Decisões judiciais, súmulas, acórdãos
  index.md                  # Índice geral da wiki
  log.md                    # Log de ingestão (auditoria)
```

---

## Regras de Ingestão

### 1. Página da Fonte (`wiki/sources/`)

Para cada arquivo em `raw/`, criar uma página em `wiki/sources/` com:

```markdown
# [Título da Fonte]

- **Tipo**: [artigo | livro | legislação | jurisprudência | notícia | relatório | outro]
- **Autor(es)**: ...
- **Data**: ...
- **Arquivo original**: `raw/nome-do-arquivo.ext`

## Resumo Estruturado

[Resumo em 3-5 parágrafos cobrindo: contexto, argumentos principais, conclusões]

## Entidades Mencionadas

- [[Nome da Entidade]]

## Conceitos-Chave

- [[Nome do Conceito]]

## Legislação Referenciada

- [[Nome da Lei ou Norma]]

## Jurisprudência Referenciada

- [[Nome da Decisão]]

## Citações Relevantes

> "Citação direta importante" (p. X)

## Conexões

- Relação com [[outra-fonte-ou-conceito]]

## Contradições

- [Se houver contradição com fonte anterior, descrever aqui com link]
```

### 2. Páginas de Entidades (`wiki/entities/`)

- Nome do arquivo: slug em kebab-case (ex: `supremo-tribunal-federal.md`)
- Se a página já existir, **atualizar** adicionando a nova fonte à seção "Fontes".
- Estrutura mínima:

```markdown
# [Nome da Entidade]

- **Tipo**: [pessoa | órgão | organização | partido | outro]
- **Descrição**: [1-2 frases]

## Fontes

- [[fonte-que-menciona]]
```

### 3. Páginas de Conceitos (`wiki/concepts/`)

- Nome do arquivo: slug em kebab-case
- Se já existir, atualizar com nova fonte.
- Estrutura mínima:

```markdown
# [Nome do Conceito]

- **Área**: [direito constitucional | direito penal | ciência política | etc.]
- **Definição**: [definição concisa]

## Fontes

- [[fonte-que-menciona]]
```

### 4. Páginas de Legislação (`wiki/legislation/`)

- Nome do arquivo: slug em kebab-case (ex: `cf-1988.md`, `lei-8080-1990.md`)
- Se já existir, atualizar.
- Estrutura mínima:

```markdown
# [Nome Completo da Norma]

- **Tipo**: [constituição | lei | decreto | portaria | resolução | outro]
- **Número**: ...
- **Data**: ...
- **Ementa**: [resumo oficial ou breve descrição]

## Fontes

- [[fonte-que-menciona]]
```

### 5. Páginas de Jurisprudência (`wiki/jurisprudence/`)

- Nome do arquivo: slug em kebab-case (ex: `adi-3510.md`)
- Se já existir, atualizar.
- Estrutura mínima:

```markdown
# [Identificação da Decisão]

- **Tribunal**: ...
- **Tipo**: [acórdão | súmula | decisão monocrática | outro]
- **Data**: ...
- **Relator**: ...
- **Ementa**: [resumo]

## Fontes

- [[fonte-que-menciona]]
```

---

## Regras de Wikilinks

- Usar `[[nome-do-arquivo]]` (sem extensão `.md`, sem caminho de pasta).
- O nome do link deve corresponder **exatamente** ao nome do arquivo-alvo (kebab-case).
- Ao criar uma nova página, verificar se já existe página semelhante antes de duplicar.

---

## Regras de Contradição

- Ao encontrar informação que **contradiga** uma fonte já ingerida, marcar na página da nova fonte na seção "Contradições".
- Formato: `Contradiz [[fonte-anterior]]: [descrição breve da divergência]`.

---

## Atualização de index.md

Após cada ingestão, atualizar `wiki/index.md` com links para todas as páginas novas e existentes, organizadas por categoria.

---

## Atualização de log.md

Após cada ingestão, adicionar entrada em `wiki/log.md`:

```markdown
## [Data] — Ingestão de [nome-do-arquivo]

- **Páginas criadas**: [lista]
- **Páginas atualizadas**: [lista]
- **Contradições encontradas**: [sim/não — detalhes]
```

---

## Convenções Gerais

- Todos os arquivos Markdown usam UTF-8.
- Nomes de arquivo sempre em **kebab-case** e minúsculas.
- Datas no formato `YYYY-MM-DD`.
- Idioma padrão: **Português (Brasil)**.
- Não inventar informação. Se algo não está claro na fonte, marcar como `[não especificado]`.
