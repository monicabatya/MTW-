# Análise Diagnóstico INSS Scarcelli v2 — Seção 11.3

- **Tipo**: relatório
- **Autor(es)**: [[make-the-way]] (documento confidencial)
- **Data**: 2026-04-09
- **Arquivo original**: `raw/analise-diagnostico-inss-scarcelli-v2.txt`

## Resumo Estruturado

O documento é um relatório confidencial da consultoria [[make-the-way]], produzido com a ferramenta Make View™, voltado à reconciliação de contribuições previdenciárias (INSS) do cliente Scarcelli. O trecho disponível corresponde à Seção 11.3 ("Impacto Técnico nos Parâmetros de Cálculo Make View"), páginas 27-28 de um relatório de 35 páginas.

A seção analisa cinco lacunas informacionais ("perguntas em branco") que comprometem a precisão do diagnóstico de recuperação tributária. Cada lacuna gera um impacto técnico específico nos cálculos produzidos pelo Make View. A primeira lacuna — falta de levantamento prévio de créditos sobre [[verbas-indenizatorias]] — pode gerar sobreposição/duplicação nos valores recuperáveis, afetando diretamente os cálculos relativos ao [[tema-985-stf]] (terço constitucional de férias) e ao [[tema-478-stf]] (13º salário indenizado). A segunda lacuna envolve verbas cuja incidência de INSS já foi retirada pelo cliente, o que exige verificação cruzada com o catálogo de rubricas [[s-1010-esocial]].

A terceira lacuna diz respeito à política de prêmios e gratificações pós-[[lei-13467-2017]] (Reforma Trabalhista), sem a qual não é possível classificar verbas como salariais ou indenizatórias com segurança jurídica. A quarta lacuna — existência de parcelamento previdenciário ativo — pode restringir a [[compensacao-per-dcomp]], afetando o roteiro de execução do plano de ação. A quinta lacuna refere-se ao início da entrega da [[dctfweb]], cuja data de migração determina a janela prescricional de cinco anos e o regime de compensação aplicável.

O documento demonstra que a ausência dessas informações pode levar a superestimação de créditos recuperáveis e insegurança jurídica na classificação de verbas, comprometendo a qualidade do diagnóstico tributário.

## Entidades Mencionadas

- [[make-the-way]]
- [[inss]]
- [[scarcelli]]

## Conceitos-Chave

- [[verbas-indenizatorias]]
- [[compensacao-per-dcomp]]
- [[s-1010-esocial]]
- [[dctfweb]]
- [[recuperacao-de-creditos-previdenciarios]]

## Legislação Referenciada

- [[lei-13467-2017]]

## Jurisprudência Referenciada

- [[tema-985-stf]]
- [[tema-478-stf]]

## Citações Relevantes

> "Cada uma das cinco perguntas em branco produz um efeito direto e rastreável sobre os parâmetros de cálculo do diagnóstico Make View."

> "Sem saber se o cliente já se apropriou de créditos previamente, qualquer valor calculado pela Make View pode estar duplicado em parte do escopo."

> "Sem saber se a empresa tem política formal pós-Lei 13.467/2017, não é possível classificar essas verbas como salariais ou indenizatórias com segurança jurídica."

> "Empresas que migraram para DCTFWeb em datas distintas têm regimes de compensação diferentes para os períodos anteriores."

## Conexões

- O impacto nos cálculos do Tema 985 e Tema 478 conecta este documento diretamente à [[recuperacao-de-creditos-previdenciarios]]
- A discussão sobre classificação de verbas pós-Reforma Trabalhista liga-se à [[lei-13467-2017]]
- A questão da compensação via PER/DCOMP e DCTFWeb conecta-se ao fluxo operacional de [[compensacao-per-dcomp]]
- O tema da [[regulacao-de-sistemas-de-ia]] da fonte anterior não tem conexão direta, mas a questão de auditoria e rastreabilidade de cálculos automatizados (Make View) tangencia a [[confianca-publica-em-ia]] em contextos de automação tributária

## Contradições

- Nenhuma contradição com fontes anteriores. A fonte anterior ([[modulo5-unidade2-video1-casebook-mit]]) trata de ética da IA e não aborda direito tributário/previdenciário.
