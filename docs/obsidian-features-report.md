# Relatorio: Caracteristicas do Obsidian para Make The Way (MTW)

**Data:** 13 de Abril de 2026  
**Projeto:** Make The Way (MTW)  
**Objetivo:** Mapear as funcionalidades do Obsidian e estruturar formas de melhorar a aplicacao MTW

---

## 1. O que e o Obsidian

Obsidian e uma aplicacao de gestao de conhecimento e notas baseada em arquivos Markdown locais. Funciona como um "segundo cerebro", permitindo conectar ideias atraves de links bidirecionais e visualizacoes em grafo.

### Principios fundamentais:
- **Dados locais:** Arquivos Markdown armazenados no dispositivo do usuario
- **Links bidirecionais:** Conexao entre notas que funciona nos dois sentidos
- **Extensibilidade:** Sistema robusto de plugins da comunidade
- **Personalizacao:** Temas, CSS customizado e layouts flexiveis

---

## 2. Caracteristicas Principais do Obsidian

### 2.1 Sistema de Notas e Vault

| Caracteristica | Descricao | Relevancia para MTW |
|---|---|---|
| Vault (Cofre) | Pasta local que contem todas as notas | Estrutura base de organizacao |
| Markdown nativo | Formato aberto e portavel | Facilita integracao e exportacao |
| Frontmatter YAML | Metadados no topo de cada nota | Tags, categorias, status de projetos |
| Templates | Modelos reutilizaveis para notas | Padronizacao de processos MTW |

### 2.2 Links e Conexoes

| Caracteristica | Descricao | Relevancia para MTW |
|---|---|---|
| Wikilinks `[[nota]]` | Links internos entre notas | Conectar projetos, tarefas e pessoas |
| Backlinks | Referencias inversas automaticas | Ver todas as conexoes de um item |
| Graph View | Visualizacao em grafo das conexoes | Mapa visual do ecossistema MTW |
| Unlinked mentions | Mencoes sem link explicito | Descobrir conexoes ocultas |
| Tags `#tag` | Categorizacao flexivel | Organizar por tema, prioridade, area |

### 2.3 Organizacao e Navegacao

| Caracteristica | Descricao | Relevancia para MTW |
|---|---|---|
| Pastas hierarquicas | Estrutura de diretorios | Organizar areas da MTW |
| Busca avancada | Pesquisa por conteudo, tags, propriedades | Encontrar informacao rapidamente |
| Bookmarks | Favoritar notas frequentes | Acesso rapido a documentos chave |
| Workspace layouts | Salvar configuracoes de paineis | Contextos de trabalho diferentes |

### 2.4 Visualizacao e Edicao

| Caracteristica | Descricao | Relevancia para MTW |
|---|---|---|
| Live Preview | Edicao e visualizacao simultanea | Produtividade na criacao de conteudo |
| Canvas | Quadro branco visual | Brainstorming e planejamento |
| Callouts | Blocos destacados de informacao | Alertas, dicas, avisos importantes |
| Mermaid diagrams | Diagramas em texto | Fluxogramas e processos MTW |
| Tabelas | Tabelas em Markdown | Comparativos e dados estruturados |

### 2.5 Plugins Core (Nativos)

| Plugin | Funcao | Aplicacao MTW |
|---|---|---|
| Daily Notes | Notas diarias automaticas | Diario de progresso MTW |
| Templates | Inserir modelos de nota | Padronizar documentos |
| Outline | Indice da nota atual | Navegacao em docs longos |
| Page Preview | Pre-visualizar links | Contexto rapido |
| Publish | Publicar notas online | Compartilhar conteudo MTW |
| Sync | Sincronizar entre dispositivos | Acesso multiplataforma |
| Slides | Apresentacoes em Markdown | Pitches e apresentacoes |
| Audio Recorder | Gravar audio | Registrar reunioes |
| Word Count | Contagem de palavras | Controle de producao |
| Backlinks | Painel de backlinks | Mapear conexoes |

### 2.6 Plugins da Comunidade (Mais relevantes)

| Plugin | Funcao | Aplicacao MTW |
|---|---|---|
| Dataview | Consultas tipo banco de dados nas notas | Dashboards e relatorios dinamicos |
| Kanban | Quadros Kanban | Gestao de tarefas e projetos |
| Calendar | Calendario integrado | Planejamento e agenda |
| Excalidraw | Desenho e diagramas | Wireframes e ideacao |
| Tasks | Gestao avancada de tarefas | Acompanhamento de acoes |
| Templater | Templates avancados com scripts | Automacao de processos |
| Periodic Notes | Notas semanais/mensais/anuais | Revisoes periodicas |
| QuickAdd | Captura rapida de informacao | Input agil de ideias |
| Admonition | Blocos de destaque avancados | Documentacao rica |
| Database Folder | Notas como banco de dados | CRM e gestao de contatos |

---

## 3. Estrutura Proposta para o Vault MTW

```
MTW-Vault/
|
|-- 00-Inbox/                    # Captura rapida de ideias
|   |-- ideias-soltas.md
|   |-- referencias-rapidas.md
|
|-- 01-Projetos/                 # Projetos ativos
|   |-- projeto-alpha/
|   |-- projeto-beta/
|   |-- _template-projeto.md
|
|-- 02-Areas/                    # Areas permanentes de responsabilidade
|   |-- marketing/
|   |-- produto/
|   |-- operacoes/
|   |-- financeiro/
|
|-- 03-Recursos/                 # Material de referencia
|   |-- ferramentas/
|   |-- frameworks/
|   |-- pesquisas/
|   |-- concorrentes/
|
|-- 04-Arquivo/                  # Projetos concluidos e material inativo
|
|-- 05-Templates/                # Modelos de notas
|   |-- template-reuniao.md
|   |-- template-projeto.md
|   |-- template-decisao.md
|   |-- template-retrospectiva.md
|
|-- 06-Diario/                   # Daily notes e reflexoes
|   |-- 2026/
|       |-- 04-abril/
|
|-- 07-Dashboards/               # Paineis de controle
|   |-- dashboard-geral.md
|   |-- dashboard-projetos.md
|   |-- dashboard-tarefas.md
|
|-- 08-Processos/                # Documentacao de processos
|   |-- onboarding.md
|   |-- fluxo-de-trabalho.md
|   |-- checklist-lancamento.md
|
|-- _attachments/                # Imagens e arquivos anexos
```

> **Metodologia:** Estrutura baseada no sistema PARA (Projects, Areas, Resources, Archive) de Tiago Forte, adaptada para o contexto MTW.

---

## 4. Formas de Melhorar a Aplicacao MTW com Obsidian

### 4.1 Gestao de Conhecimento

**Problema atual:** Informacoes dispersas em diferentes plataformas  
**Solucao Obsidian:**
- Centralizar toda documentacao em um vault unico
- Usar links bidirecionais para conectar decisoes a projetos
- Implementar Dataview para criar dashboards automaticos
- Tags padronizadas para categorizar conteudo

**Acoes:**
- [ ] Definir taxonomia de tags para MTW
- [ ] Criar templates para os tipos de documento mais usados
- [ ] Configurar Daily Notes para registro diario
- [ ] Implementar queries Dataview para dashboards

### 4.2 Gestao de Projetos

**Problema atual:** Falta de visibilidade do progresso dos projetos  
**Solucao Obsidian:**
- Plugin Kanban para visualizacao de status
- Plugin Tasks para rastreamento de tarefas com datas
- Queries Dataview para relatorios automaticos de progresso
- Templates de projeto com checklist padronizado

**Acoes:**
- [ ] Instalar e configurar plugin Kanban
- [ ] Definir fluxo de status (Backlog > Em Progresso > Revisao > Concluido)
- [ ] Criar template de projeto com campos obrigatorios
- [ ] Configurar dashboard de projetos com Dataview

### 4.3 Documentacao de Processos

**Problema atual:** Processos nao documentados ou desatualizados  
**Solucao Obsidian:**
- Pasta dedicada a processos com templates
- Diagramas Mermaid para fluxogramas visuais
- Versionamento via Git para historico de mudancas
- Callouts para destacar pontos criticos

**Acoes:**
- [ ] Mapear processos criticos da MTW
- [ ] Criar fluxogramas em Mermaid para cada processo
- [ ] Estabelecer rotina de revisao trimestral
- [ ] Definir responsaveis por cada documento

### 4.4 Tomada de Decisao

**Problema atual:** Decisoes sem registro formal ou contexto  
**Solucao Obsidian:**
- Template de ADR (Architecture Decision Record) adaptado
- Links para contexto, alternativas consideradas e resultados
- Tag `#decisao` para facil localizacao
- Backlinks automaticos mostram impacto das decisoes

**Acoes:**
- [ ] Criar template de registro de decisao
- [ ] Documentar decisoes retroativamente (ultimos 3 meses)
- [ ] Linkar decisoes aos projetos afetados

### 4.5 Comunicacao e Alinhamento

**Problema atual:** Informacao perdida em chats e emails  
**Solucao Obsidian:**
- Notas de reuniao com template padronizado
- MOCs (Maps of Content) por area tematica
- Publish para compartilhar documentos externamente
- Canvas para sessoes de brainstorming colaborativo

**Acoes:**
- [ ] Criar template de ata de reuniao
- [ ] Implementar MOCs para areas principais
- [ ] Avaliar Obsidian Publish para documentacao publica
- [ ] Treinar equipe no uso basico do Obsidian

### 4.6 Automacao e Produtividade

**Problema atual:** Tarefas repetitivas consomem tempo  
**Solucao Obsidian:**
- Templater para automacao de criacao de notas
- QuickAdd para captura rapida com formularios
- Periodic Notes para revisoes automaticas
- Hotkeys customizados para acoes frequentes

**Acoes:**
- [ ] Configurar Templater com scripts uteis
- [ ] Criar macros QuickAdd para fluxos comuns
- [ ] Definir cadencia de revisoes (diaria, semanal, mensal)
- [ ] Mapear atalhos de teclado mais produtivos

---

## 5. Roadmap de Implementacao

### Fase 1 - Fundacao (Semana 1-2)
- Criar estrutura de pastas do vault
- Instalar plugins essenciais (Dataview, Kanban, Tasks, Templater)
- Criar templates basicos (projeto, reuniao, daily note)
- Configurar Daily Notes e Periodic Notes
- Definir convencoes de nomenclatura e tags

### Fase 2 - Migracao (Semana 3-4)
- Migrar documentos existentes para o vault
- Criar links entre notas relacionadas
- Documentar processos criticos
- Configurar primeiros dashboards Dataview

### Fase 3 - Otimizacao (Semana 5-6)
- Refinar templates com base no uso real
- Criar MOCs para areas principais
- Implementar automacoes com Templater e QuickAdd
- Configurar Canvas para planejamento visual

### Fase 4 - Escala (Semana 7-8)
- Treinar equipe no uso do Obsidian
- Avaliar Obsidian Sync ou alternativas (Git)
- Implementar metricas de uso e adocao
- Revisao geral e ajustes

---

## 6. Metricas de Sucesso

| Metrica | Baseline | Meta (90 dias) |
|---|---|---|
| Notas criadas por semana | 0 | 15+ |
| Processos documentados | 0 | 10+ |
| Links entre notas | 0 | 100+ |
| Templates ativos | 0 | 8+ |
| Dashboards funcionais | 0 | 3+ |
| Decisoes registradas | 0 | 20+ |
| Tempo para encontrar informacao | Alto | Reduzir 60% |

---

## 7. Riscos e Mitigacoes

| Risco | Impacto | Mitigacao |
|---|---|---|
| Baixa adocao pela equipe | Alto | Treinamento pratico + templates prontos |
| Vault desorganizado | Medio | Convencoes claras + revisoes periodicas |
| Dependencia de plugins | Medio | Priorizar plugins estaveis e populares |
| Perda de dados | Alto | Backup via Git + Sync |
| Curva de aprendizado | Medio | Onboarding gradual + documentacao interna |

---

## 8. Proximos Passos Imediatos

1. **Validar esta estrutura** com stakeholders da MTW
2. **Instalar o Obsidian** e criar o vault com a estrutura proposta
3. **Configurar Git** para versionamento do vault
4. **Criar os 4 templates prioritarios:** projeto, reuniao, daily note, decisao
5. **Instalar plugins fase 1:** Dataview, Kanban, Tasks, Templater, Calendar

---

*Documento criado como parte da iniciativa de estruturacao da gestao de conhecimento da Make The Way.*
