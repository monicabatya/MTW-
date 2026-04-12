# Regras do Projeto - Second Brain (Metodo Karpathy)

## Visao Geral

Este vault e um Second Brain pessoal usando o Metodo Karpathy com Claude Code + Obsidian.
A estrutura usa duas pastas principais: RAW (fontes brutas) e WIKI (conteudo organizado pela IA).

## Estrutura de Pastas

```
Vault/
  RAW/          -> fontes brutas (artigos, PDFs, transcricoes, notas)
  WIKI/         -> paginas organizadas pela IA com links entre temas
  index.md      -> mapa geral com todos os temas e links
  log.md        -> historico de todas as acoes da IA
  claude.md     -> este arquivo, regras do projeto
```

## Regras para Processamento de Conteudo

### Ao processar um arquivo RAW:

1. **Leia o arquivo completo** na pasta RAW
2. **Entenda o conteudo** - identifique temas, conceitos-chave e relacoes
3. **Crie ou atualize paginas WIKI** correspondentes:
   - Uma pagina por tema/conceito principal
   - Use `[[links]]` no estilo Obsidian para conectar temas relacionados
   - Inclua a fonte original com link para o arquivo RAW: `Fonte: [[RAW/nome-do-arquivo]]`
4. **Atualize o index.md** - adicione novos temas e links
5. **Registre no log.md** - documente o que foi processado

### Formato das paginas WIKI:

```markdown
# Nome do Tema

> Resumo em 1-2 frases

## Pontos Principais

- Ponto 1
- Ponto 2

## Conexoes

- Relacionado a: [[outro-tema]], [[mais-um-tema]]

## Fontes

- [[RAW/nome-do-arquivo-original]]

## Notas

Detalhes adicionais, citacoes relevantes, insights.
```

### Regras de nomeacao:

- Arquivos WIKI: usar kebab-case em portugues (ex: `inteligencia-artificial.md`)
- Sem acentos nos nomes de arquivo (usar dentro do conteudo e ok)
- Titulos dentro dos arquivos podem ter acentos normalmente

## Regras para Lint / Manutencao

Ao rodar lint na WIKI:

1. Verifique links quebrados (paginas referenciadas que nao existem)
2. Identifique paginas orfas (sem nenhum link apontando para elas)
3. Sugira conexoes entre temas que parecem relacionados mas nao estao linkados
4. Atualize o index.md com novos temas encontrados
5. Registre todas as acoes no log.md

## Regras para Perguntas

Ao responder perguntas sobre o conteudo:

1. Busque nas paginas WIKI primeiro (conteudo ja organizado)
2. Se necessario, consulte os arquivos RAW para detalhes
3. Sempre cite as fontes com links para os arquivos relevantes
4. Aponte lacunas - se a pergunta revela um tema nao coberto, sugira adicionar conteudo

## Limites

- WIKI: otimizado para ate 1000 documentos .md
- Todo conteudo novo deve ir primeiro na pasta RAW
- A IA organiza, mas o humano decide o que adicionar
