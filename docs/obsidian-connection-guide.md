# Conectando o Claude ao Obsidian

## Visão Geral

Existem 3 formas de conectar o Claude Code ao seu vault do Obsidian:

| Método | Dificuldade | Melhor para |
|--------|-------------|-------------|
| Acesso direto ao vault | Fácil | Ler/editar notas rapidamente |
| MCP Server (Obsidian REST API) | Médio | Integração completa e persistente |
| Sincronização via Git | Médio | Backup e versionamento |

---

## Método 1: Acesso Direto ao Vault (Recomendado para começar)

O Obsidian armazena tudo como arquivos `.md` em uma pasta local. O Claude Code pode ler e editar esses arquivos diretamente.

### Passos:

1. **Descubra o caminho do seu vault:**
   - Abra o Obsidian
   - Vá em `Settings` → `About` → veja o caminho do vault
   - Exemplo: `~/Documents/MeuVault` ou `~/Obsidian/MeuVault`

2. **Abra o Claude Code no diretório do vault:**
   ```bash
   cd ~/Documents/MeuVault
   claude
   ```

3. **Ou peça ao Claude para navegar até o vault:**
   ```
   Leia os arquivos em ~/Documents/MeuVault/
   ```

### Exemplos de uso:
```
# Listar todas as notas
Liste todos os arquivos .md no meu vault

# Ler uma nota específica
Leia a nota "Projetos/MTW.md"

# Criar uma nova nota
Crie uma nota em "Daily/2026-04-12.md" com o resumo do dia

# Buscar conteúdo
Procure todas as notas que mencionam "reunião"
```

---

## Método 2: MCP Server com Obsidian REST API

Este método cria uma ponte permanente entre o Claude e o Obsidian usando o Model Context Protocol.

### Pré-requisitos:
- Plugin **"Local REST API"** instalado no Obsidian
- Node.js instalado na máquina

### Passo 1: Instalar o plugin no Obsidian

1. Abra o Obsidian
2. Vá em `Settings` → `Community Plugins` → `Browse`
3. Procure por **"Local REST API"**
4. Instale e ative o plugin
5. Nas configurações do plugin, anote a **API Key** gerada

### Passo 2: Configurar o MCP Server

Adicione ao arquivo `~/.claude/settings.json`:

```json
{
  "mcpServers": {
    "obsidian": {
      "command": "npx",
      "args": ["-y", "obsidian-mcp-rest"],
      "env": {
        "OBSIDIAN_API_KEY": "sua-api-key-aqui",
        "OBSIDIAN_API_URL": "https://127.0.0.1:27124"
      }
    }
  }
}
```

### Passo 3: Reiniciar o Claude Code

```bash
claude
```

Agora o Claude terá acesso direto ao Obsidian com ferramentas como:
- Listar notas
- Ler/criar/editar notas
- Buscar conteúdo
- Gerenciar tags e links

---

## Método 3: Sincronização via Git

Transforme seu vault do Obsidian em um repositório Git para versionamento e acesso remoto.

### Passo 1: Inicializar Git no vault

```bash
cd ~/Documents/MeuVault
git init
git add .
git commit -m "Inicializar vault do Obsidian"
```

### Passo 2: Adicionar .gitignore

Crie um `.gitignore` no vault:

```
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.obsidian/plugins/*/data.json
.trash/
```

### Passo 3: Conectar ao repositório remoto

```bash
git remote add origin https://github.com/seu-usuario/seu-vault.git
git push -u origin main
```

### Passo 4: Usar o Claude Code com o vault

```bash
git clone https://github.com/seu-usuario/seu-vault.git
cd seu-vault
claude
```

---

## Dicas de Uso

### Comandos úteis para pedir ao Claude:

- **"Resuma todas as minhas notas sobre [tema]"**
- **"Crie uma nota daily para hoje"**
- **"Encontre links quebrados no meu vault"**
- **"Organize minhas notas por tags"**
- **"Crie um índice/MOC (Map of Content) para [pasta]"**
- **"Extraia todos os TODOs das minhas notas"**

### Templates úteis:

O Claude pode criar e gerenciar templates para:
- Daily Notes
- Meeting Notes
- Project Notes
- Book Notes
- Weekly Reviews

---

## Troubleshooting

| Problema | Solução |
|----------|---------|
| Claude não encontra o vault | Verifique o caminho com `ls ~/Documents/` |
| API Key inválida | Regenere no plugin Local REST API |
| MCP não conecta | Verifique se o Obsidian está aberto e o plugin ativo |
| Arquivos com caracteres especiais | Use aspas no caminho: `"Nota com espaços.md"` |
