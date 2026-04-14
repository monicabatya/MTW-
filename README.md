# MTW-

Repositório pessoal de cofres do Obsidian.

## Cofres

### 🏛️ CVO — Chief Visionary Officer
Cofre dedicado ao papel de Chief Visionary Officer, organizado segundo o método **Zettelkasten** (Luhmann) adaptado para pensamento estratégico de longo prazo.

- **Localização:** [`/CVO`](./CVO)
- **Ponto de entrada:** [`CVO/Home.md`](./CVO/Home.md)
- **Estrutura:**

```
CVO/
├── .obsidian/                  # configuração do cofre
├── 00 - Caixa de Entrada/      # captura sem filtro
├── 01 - Notas Fugazes/         # ideias rápidas (temporárias)
├── 02 - Notas de Literatura/   # resumos de fontes externas
├── 03 - Notas Permanentes/     # ideias atômicas e conectadas
├── 04 - Indices (MOCs)/        # mapas temáticos
├── 05 - Templates/             # modelos de nota
├── 06 - Anexos/                # mídia e arquivos
├── 07 - Diário/                # daily notes
└── Home.md                     # página inicial
```

## Como abrir o cofre CVO no Obsidian

1. Clone este repositório:
   ```bash
   git clone https://github.com/monicabatya/mtw-.git
   ```
2. No Obsidian, escolha **Abrir pasta como cofre** e selecione `mtw-/CVO`.
3. A configuração do cofre já está versionada (plugins principais, templates, daily notes, grafo colorido por tipo).

## Sincronização via Git

O `.gitignore` já ignora arquivos voláteis (`workspace`, `cache`, `.trash/`, etc.), mantendo versionadas apenas as notas e as configurações úteis ao cofre.

### Opção A — Manual
Execute `git pull` / `git add` / `git commit` / `git push` no terminal.

### Opção B — Automática com o plugin **Obsidian Git** (recomendado)

O [Obsidian Git](https://github.com/Vinzent03/obsidian-git) versiona e sincroniza o cofre em segundo plano, sem sair do Obsidian.

**1. Pré-requisitos**
- Git instalado no sistema (no Windows, [Git for Windows](https://git-scm.com/download/win); no macOS/Linux, já costuma vir instalado).
- O cofre já clonado a partir deste repositório (`git clone …`).
- Para mobile (iOS/Android), o plugin usa `isomorphic-git` e não requer Git instalado — mas requer o cofre já clonado (ex.: via Working Copy no iOS).

**2. Instalar o plugin**
1. No Obsidian, abra **Configurações → Plugins da comunidade** e ative o modo comunidade (se ainda não estiver).
2. Clique em **Procurar**, pesquise por `Obsidian Git` (autor: *Vinzent03*) e instale.
3. Ative o plugin na lista de plugins da comunidade.

**3. Configuração sugerida (desktop)**
Em **Configurações → Obsidian Git**:

| Opção | Valor sugerido | Por quê |
|---|---|---|
| Vault backup interval (minutes) | `10` | Commit automático a cada 10 min se houver mudanças |
| Auto pull interval (minutes) | `10` | Puxa alterações de outros dispositivos |
| Pull updates on startup | `true` | Evita conflitos começando sempre atualizado |
| Push on backup | `true` | Envia commits automaticamente |
| Commit message on auto backup | `vault backup: {{date}}` | Mensagem padrão com timestamp |
| Disable notifications | `false` | Mantém notificações para detectar conflitos |
| Disable push | `false` | Queremos enviar para o remoto |
| Current branch | `main` (ou a branch que você usa) | — |

**4. Configuração para mobile (iOS/Android)**
- Ative **"Disable on this device"** como `false`.
- Como o Git em mobile é mais lento, aumente o intervalo de backup para `20–30 min`.
- Configure credenciais: **Author name / Author email** (mesmo email da sua conta GitHub).
- Use um **Personal Access Token** (PAT) do GitHub no lugar de senha: gere em [github.com/settings/tokens](https://github.com/settings/tokens) com escopo `repo`.

**5. Resolver conflitos**
Se o plugin reportar conflito:
1. Abra o arquivo afetado — o Obsidian mostra os marcadores `<<<<<<<` / `=======` / `>>>>>>>`.
2. Edite manualmente, remova os marcadores e salve.
3. Use o comando **"Obsidian Git: Commit all changes"** (paleta de comandos: `Ctrl/Cmd + P`).

**6. Atalhos úteis (paleta de comandos)**
- `Obsidian Git: Create backup` → commit + push imediato.
- `Obsidian Git: Pull` → puxa alterações agora.
- `Obsidian Git: Open source control view` → UI de stage/commit manual.
