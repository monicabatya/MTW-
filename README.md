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

O `.gitignore` já ignora arquivos voláteis (`workspace`, `cache`, `.trash/`, etc.), mantendo versionadas apenas as notas e as configurações úteis ao cofre. Para sincronizar entre dispositivos, faça `git pull` / `git push` manualmente ou use o plugin comunitário **Obsidian Git**.
