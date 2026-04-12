# MTW - Meu Second Brain com IA

Second Brain pessoal usando o **Metodo Karpathy** com **Claude Code + Obsidian**.

## Como Funciona

```
1. Preparar  ->  2. Configurar  ->  3. Jogar Conteudo  ->  4. IA Organiza  ->  5. Perguntar  ->  6. Manter
```

### Fluxo

1. **Preparar** - Instalar Obsidian e Claude Code, criar o Vault
2. **Configurar** - Estrutura de pastas RAW/WIKI, index, log e claude.md
3. **Jogar Conteudo** - Artigos, PDFs, transcricoes vao para a pasta `RAW/`
4. **IA Organiza** - Claude le o RAW, cria paginas na `WIKI/` com links entre temas
5. **Perguntar** - Pergunte sobre qualquer coisa e a IA encontra relacoes
6. **Manter** - Adicione conteudo novo, rode lint para limpar a WIKI

## Estrutura do Vault

```
MTW-/
  RAW/          -> fontes brutas (artigos, PDFs, transcricoes)
  WIKI/         -> conteudo organizado pela IA com links
  index.md      -> mapa geral de todos os temas
  log.md        -> historico de processamento
  claude.md     -> regras do projeto para a IA
```

## Como Usar

### Adicionar conteudo
Coloque qualquer arquivo na pasta `RAW/` - artigos, PDFs, transcricoes de videos/reunioes, notas soltas.

### Processar com IA
Peca para o Claude processar o conteudo novo. Ele vai:
- Ler e entender o conteudo
- Criar paginas organizadas na `WIKI/` com links `[[entre temas]]`
- Atualizar o `index.md` com novos temas
- Registrar tudo no `log.md`

### Perguntar
Faca perguntas sobre qualquer tema. A IA busca nas paginas WIKI e RAW, encontra relacoes entre temas, e aponta lacunas no conhecimento.

### Manter
- Adicione conteudo novo regularmente
- Rode lint para identificar links quebrados e paginas orfas
- A WIKI cresce e se conecta com o tempo

## WIKI vs RAG

| | WIKI | RAG |
|---|---|---|
| **Capacidade** | Ate 1000 docs | Milhoes de docs |
| **Formato** | Apenas .md | Qualquer formato |
| **Infraestrutura** | Nenhuma (local) | Requer servidor |
| **Tokens** | 95% menos tokens | Mais tokens por consulta |
