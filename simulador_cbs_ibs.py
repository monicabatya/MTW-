#!/usr/bin/env python3
"""
SIMULADOR DE IMPACTO CBS/IBS — SIMPLES NACIONAL × REFORMA TRIBUTÁRIA

Simula o impacto da Reforma Tributária brasileira sobre empresas optantes
pelo Simples Nacional, comparando três cenários:

  1. Atual (2025)        — Regime Simples Nacional com DAS vigente
  2. Transição (2026-27) — DAS + CBS adicional na fase de transição
  3. IVA Pleno (2032)    — CBS+IBS integrados ao DAS (regime final)

Baseado nos dados de 2025 da VIVAZ TECNOLOGIA LTDA.

Uso:
  python simulador_cbs_ibs.py
  python simulador_cbs_ibs.py --receita-mensal 40000
  python simulador_cbs_ibs.py --csv relatorio.csv --json relatorio.json
  python simulador_cbs_ibs.py --help
"""

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Optional


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  ANSI Terminal Colors
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class Cor:
    """ANSI color codes for terminal output."""
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    DIM    = "\033[2m"
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"

    @classmethod
    def desativar(cls):
        for attr in list(vars(cls)):
            if attr.isupper() and isinstance(getattr(cls, attr), str):
                setattr(cls, attr, "")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Formatting Utilities
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def fmt_brl(valor: float) -> str:
    """Format as Brazilian Real: R$ 1.234,56"""
    formatted = f"{abs(valor):,.2f}"
    formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    sign = "-" if valor < 0 else ""
    return f"R$ {sign}{formatted}"


def fmt_pct(valor: float) -> str:
    """Format as percentage: 24,3%"""
    return f"{valor * 100:.1f}%".replace(".", ",")


def fmt_var(valor: Optional[float]) -> str:
    """Format variation: +23,6% or —"""
    if valor is None:
        return "—"
    sign = "+" if valor >= 0 else ""
    return f"{sign}{valor * 100:.1f}%".replace(".", ",")


def _strip_ansi(text: str) -> str:
    return re.sub(r"\033\[[0-9;]*m", "", text)


def _rjust(text: str, width: int) -> str:
    """Right-justify text accounting for ANSI escape codes."""
    visible = len(_strip_ansi(text))
    pad = max(0, width - visible)
    return " " * pad + text


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Data Classes
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

@dataclass
class Parametros:
    """Parâmetros de entrada para o simulador CBS/IBS.

    Valores padrão baseados nos dados de Dez/2025 da VIVAZ TECNOLOGIA LTDA.
    Todos os percentuais são expressos como fração (ex: 0.243 = 24,3%).
    """
    # ── Receita ──
    receita_bruta_mensal: float = 35_460.00       # Ref. DAS Dez/2025
    receita_anual_projetada: float = 1_544_067.13  # RBA 2025 — fonte PGDAS-D

    # ── Perfil de clientes ──
    pct_clientes_b2b: float = 0.58                # % clientes Lucro Presumido/Real
    pct_contratos_clausula_cbs: float = 0.80      # % contratos com cláusula CBS

    # ── Alíquotas — Reforma Tributária ──
    aliquota_cbs_simples: float = 0.03            # CBS Simples Nacional 2027 (est.)
    aliquota_ibs_municipal: float = 0.009         # IBS Municipal Simples 2027 (est.)
    aliquota_ibs_estadual: float = 0.1328         # IBS Estadual (est.)

    # ── DAS atual ──
    aliquota_das_efetiva: float = 0.243           # Alíquota DAS efetiva Dez/2025

    # ── Fornecedores ──
    pct_fornecedores_sem_credito: float = 0.30    # % fornecedores sem crédito IBS
    total_compras_anuais: float = 442_358.75      # Total compras anuais 2025

    # ── Taxa de crédito não recuperável ──
    taxa_credito_nao_recuperavel: float = 0.198   # IVA embutido não creditável

    # ── Projeções ──
    taxa_crescimento_receita: float = 0.0385      # Crescimento receita a.a.
    fator_crescimento_compras_2032: float = 1.25  # Fator compras 2025→2032

    # ── Taxas de repasse IVA B2B por cenário ──
    taxa_repasse_b2b_transicao: float = 0.039     # CBS + IBS Municipal
    taxa_repasse_b2b_pleno: float = 0.237         # IVA referência setorial


@dataclass
class ResultadoCenario:
    """Resultado calculado para um cenário simulado."""
    cenario: str
    ano: str
    receita_projetada: float
    carga_tributaria: float
    aliquota_efetiva: float
    impacto_cbs_ibs_b2b: float
    perda_credito_fornecedores: float
    resultado_liquido: float
    variacao_vs_atual: Optional[float]
    recomendacao: str


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Simulator Engine
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class SimuladorCBS:
    """Simulador de Impacto CBS/IBS para empresas do Simples Nacional.

    Fórmulas principais (por mês):
      Carga Tributária  = Receita × Alíquota Efetiva
      Impacto CBS B2B   = Receita × %B2B × Taxa Repasse IVA
      Perda Crédito     = Compras Mensais × %Sem Crédito × Taxa Não Recuperável
      Resultado Líquido = Receita − Carga − Impacto − Perda
    """

    def __init__(self, params: Optional[Parametros] = None):
        self.p = params or Parametros()

    @property
    def compras_mensais(self) -> float:
        return self.p.total_compras_anuais / 12

    @property
    def carga_ibs_cbs_anual(self) -> float:
        """Carga IBS+CBS estimada total anual 2027."""
        taxa = (self.p.aliquota_cbs_simples
                + self.p.aliquota_ibs_municipal
                + self.p.aliquota_ibs_estadual)
        return self.p.receita_anual_projetada * taxa

    def _perda_credito(self, compras_mes: float) -> float:
        """Perda de crédito = compras × %sem crédito × taxa não recuperável."""
        return (compras_mes
                * self.p.pct_fornecedores_sem_credito
                * self.p.taxa_credito_nao_recuperavel)

    # ── Cenário 1: Atual (Simples Nacional 2025) ──────────────────────────

    def cenario_atual(self) -> ResultadoCenario:
        """DAS vigente, sem CBS/IBS separado."""
        p = self.p
        receita = p.receita_bruta_mensal
        carga = receita * p.aliquota_das_efetiva
        impacto = 0.0
        perda = self._perda_credito(self.compras_mensais)
        resultado = receita - carga - impacto - perda

        return ResultadoCenario(
            cenario="Atual — Simples",
            ano="2025",
            receita_projetada=receita,
            carga_tributaria=carga,
            aliquota_efetiva=p.aliquota_das_efetiva,
            impacto_cbs_ibs_b2b=impacto,
            perda_credito_fornecedores=perda,
            resultado_liquido=resultado,
            variacao_vs_atual=None,
            recomendacao=(
                "Manter Simples Nacional enquanto RBT12 < limite. "
                "Monitorar RBT12."
            ),
        )

    # ── Cenário 2: Transição CBS (2026-2027) ──────────────────────────────

    def cenario_transicao(self, carga_base: float) -> ResultadoCenario:
        """DAS + CBS adicional. IBS começa a ser cobrado.

        Alíq. efetiva = DAS + CBS Simples (24,3% + 3,0% = 27,3%).
        Compras mantidas no patamar atual (sem crescimento no curto prazo).
        """
        p = self.p
        receita = p.receita_bruta_mensal * (1 + p.taxa_crescimento_receita) ** 2
        aliq = p.aliquota_das_efetiva + p.aliquota_cbs_simples
        carga = receita * aliq
        impacto = receita * p.pct_clientes_b2b * p.taxa_repasse_b2b_transicao
        perda = self._perda_credito(self.compras_mensais)
        resultado = receita - carga - impacto - perda
        var = (carga / carga_base - 1) if carga_base else None

        return ResultadoCenario(
            cenario="Transição CBS",
            ano="2026-2027",
            receita_projetada=receita,
            carga_tributaria=carga,
            aliquota_efetiva=aliq,
            impacto_cbs_ibs_b2b=impacto,
            perda_credito_fornecedores=perda,
            resultado_liquido=resultado,
            variacao_vs_atual=var,
            recomendacao=(
                "Incluir cláusulas CBS em todos os contratos. "
                "Monitorar RBT12."
            ),
        )

    # ── Cenário 3: IVA Dual Pleno (2032) ──────────────────────────────────

    def cenario_iva_pleno(self, carga_base: float) -> ResultadoCenario:
        """CBS+IBS totalmente integrados ao DAS.

        Alíq. efetiva retorna ao patamar DAS (24,3%) com IVA embutido.
        Compras projetadas com fator de crescimento de longo prazo.
        """
        p = self.p
        receita = p.receita_bruta_mensal * (1 + p.taxa_crescimento_receita) ** 7
        aliq = p.aliquota_das_efetiva
        carga = receita * aliq
        impacto = receita * p.pct_clientes_b2b * p.taxa_repasse_b2b_pleno
        compras = self.compras_mensais * p.fator_crescimento_compras_2032
        perda = self._perda_credito(compras)
        resultado = receita - carga - impacto - perda
        var = (carga / carga_base - 1) if carga_base else None

        return ResultadoCenario(
            cenario="IVA Dual Pleno",
            ano="2032",
            receita_projetada=receita,
            carga_tributaria=carga,
            aliquota_efetiva=aliq,
            impacto_cbs_ibs_b2b=impacto,
            perda_credito_fornecedores=perda,
            resultado_liquido=resultado,
            variacao_vs_atual=var,
            recomendacao=(
                "Avaliar migração para Lucro Presumido. "
                "Reestruturar contratos B2B para absorver IBS."
            ),
        )

    # ── Executar todos ────────────────────────────────────────────────────

    def simular(self) -> List[ResultadoCenario]:
        """Calcula os três cenários e retorna lista de resultados."""
        atual = self.cenario_atual()
        trans = self.cenario_transicao(atual.carga_tributaria)
        pleno = self.cenario_iva_pleno(atual.carga_tributaria)
        return [atual, trans, pleno]


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Console Report
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def relatorio_console(params: Parametros, cenarios: List[ResultadoCenario]):
    C = Cor
    W = 80

    # ── Header ──
    print()
    print(f"{C.CYAN}{C.BOLD}{'=' * W}{C.RESET}")
    print(f"{C.CYAN}{C.BOLD}  SIMULADOR DE IMPACTO CBS/IBS — SIMPLES NACIONAL x REFORMA TRIBUTARIA{C.RESET}")
    print(f"{C.DIM}  Baseado nos dados de 2025 — VIVAZ TECNOLOGIA LTDA{C.RESET}")
    print(f"{C.DIM}  Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}{C.RESET}")
    print(f"{C.CYAN}{C.BOLD}{'=' * W}{C.RESET}")

    # ── Parameters ──
    print()
    print(f"{C.YELLOW}{C.BOLD}  PARAMETROS DE ENTRADA{C.RESET}")
    print(f"  {'─' * (W - 4)}")

    sim = SimuladorCBS(params)

    linhas = [
        ("Receita Bruta Mensal (R$)",        fmt_brl(params.receita_bruta_mensal),        "Ref. DAS Dez/2025"),
        ("Receita Anual Projetada (R$)",      fmt_brl(params.receita_anual_projetada),     "RBA 2025 — PGDAS-D"),
        ("% Clientes B2B (LP/LR)",           fmt_pct(params.pct_clientes_b2b),            "Lucro Presumido/Real"),
        ("% Contratos c/ clausula CBS",      fmt_pct(params.pct_contratos_clausula_cbs),  "Est. conservadora"),
        ("Aliquota CBS Simples (est.)",      fmt_pct(params.aliquota_cbs_simples),        "Aguardando regulamentacao"),
        ("Aliquota IBS Municipal (est.)",    fmt_pct(params.aliquota_ibs_municipal),      "Varia por municipio"),
        ("Aliquota IBS Estadual (est.)",     fmt_pct(params.aliquota_ibs_estadual),       "Estimativa"),
        ("Aliquota DAS Efetiva",             fmt_pct(params.aliquota_das_efetiva),        "Fonte: DAS Dez/2025"),
        ("% Fornecedores s/ credito IBS",    fmt_pct(params.pct_fornecedores_sem_credito),"Baseado em NF-e"),
        ("Total Compras Anuais (R$)",        fmt_brl(params.total_compras_anuais),        "NF_Entradas — 92 notas"),
        ("Crescimento Receita (a.a.)",       fmt_pct(params.taxa_crescimento_receita),    "Projecao"),
    ]

    for nome, valor, obs in linhas:
        obs_str = f"  {C.DIM}{obs}{C.RESET}" if obs else ""
        print(f"  {nome:<36} {C.GREEN}{valor:>17}{C.RESET}{obs_str}")

    print(f"  {'─' * (W - 4)}")
    print(f"  {'Carga IBS+CBS est. anual 2027':<36} {C.RED}{fmt_brl(sim.carga_ibs_cbs_anual):>17}{C.RESET}  {C.DIM}Calculado automaticamente{C.RESET}")
    print(f"  {'Carga PIS+COFINS atual no Simples':<36} {'Incluso no DAS':>17}  {C.DIM}Simples Nacional{C.RESET}")

    # ── Scenario Comparison ──
    print()
    print(f"{C.CYAN}{C.BOLD}  CENARIOS DE IMPACTO FINANCEIRO — 2026 vs 2027 vs 2032 (IVA PLENO){C.RESET}")
    print(f"  {'─' * (W - 4)}")

    LBL = 24
    C1, C2, C3 = 16, 18, 17

    hdr = (f"  {'':>{LBL}}  {C.BOLD}{'Atual (2025)':>{C1}}"
           f"  {'Transicao (26-27)':>{C2}}"
           f"  {'IVA Pleno (2032)':>{C3}}{C.RESET}")
    print(hdr)
    print(f"  {'─' * (W - 4)}")

    c = cenarios

    def row(label: str, vals: List[str]):
        print(f"  {label:<{LBL}}"
              f"  {_rjust(vals[0], C1)}"
              f"  {_rjust(vals[1], C2)}"
              f"  {_rjust(vals[2], C3)}")

    row("Receita Projetada",
        [fmt_brl(s.receita_projetada) for s in c])

    row("Carga Tributaria",
        [f"{C.RED}{fmt_brl(s.carga_tributaria)}{C.RESET}" for s in c])

    row("Aliq. Efetiva",
        [fmt_pct(s.aliquota_efetiva) for s in c])

    row("Impacto CBS/IBS B2B",
        [fmt_brl(s.impacto_cbs_ibs_b2b) if s.impacto_cbs_ibs_b2b > 0
         else "—" for s in c])

    row("Perda Cred. Fornec.",
        [f"{C.RED}{fmt_brl(s.perda_credito_fornecedores)}{C.RESET}"
         for s in c])

    row("Resultado Liq. Est.",
        [f"{C.GREEN}{fmt_brl(s.resultado_liquido)}{C.RESET}" for s in c])

    row("vs. Atual (carga)",
        [f"{C.YELLOW}{fmt_var(s.variacao_vs_atual)}{C.RESET}" for s in c])

    print(f"  {'─' * (W - 4)}")

    # ── Recommendations ──
    print()
    print(f"{C.YELLOW}{C.BOLD}  RECOMENDACOES POR CENARIO{C.RESET}")
    print(f"  {'─' * (W - 4)}")

    for s in c:
        print(f"  {C.BOLD}> {s.cenario} ({s.ano}):{C.RESET}")
        words = s.recomendacao.split()
        line = "    "
        for word in words:
            if len(line) + len(word) + 1 > W - 4:
                print(f"  {line}")
                line = "    " + word
            else:
                line = (line + " " + word) if line.strip() else ("    " + word)
        if line.strip():
            print(f"  {line}")
        print()

    # ── Executive Summary ──
    atual, trans, pleno = c
    delta_carga_anual = (pleno.carga_tributaria - atual.carga_tributaria) * 12
    delta_impacto_anual = pleno.impacto_cbs_ibs_b2b * 12
    delta_perda_anual = (pleno.perda_credito_fornecedores
                         - atual.perda_credito_fornecedores) * 12

    print(f"{C.CYAN}{C.BOLD}  RESUMO EXECUTIVO (impacto anualizado 2025 → 2032){C.RESET}")
    print(f"  {'─' * (W - 4)}")
    print(f"  Aumento carga tributaria (anual):   {C.RED}{fmt_brl(delta_carga_anual):>17}{C.RESET}")
    print(f"  Impacto CBS/IBS em B2B (anual):     {C.RED}{fmt_brl(delta_impacto_anual):>17}{C.RESET}")
    print(f"  Aumento perda credito (anual):      {C.RED}{fmt_brl(delta_perda_anual):>17}{C.RESET}")
    print(f"  Variacao carga vs. atual:           {C.YELLOW}{fmt_var(pleno.variacao_vs_atual):>17}{C.RESET}")
    print()
    print(f"{C.CYAN}{C.BOLD}{'=' * W}{C.RESET}")
    print()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  File Exports
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def exportar_csv(cenarios: List[ResultadoCenario], filepath: str):
    """Exporta cenários para CSV (delimitador ; para compatibilidade BR)."""
    headers = [
        "Cenario", "Ano", "Receita Projetada", "Carga Tributaria",
        "Aliq. Efetiva", "Impacto CBS/IBS B2B", "Perda Cred. Fornecedores",
        "Resultado Liq. Est.", "vs. Atual", "Recomendacao",
    ]
    with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(headers)
        for s in cenarios:
            writer.writerow([
                s.cenario,
                s.ano,
                f"{s.receita_projetada:.2f}",
                f"{s.carga_tributaria:.2f}",
                f"{s.aliquota_efetiva * 100:.1f}%",
                f"{s.impacto_cbs_ibs_b2b:.2f}" if s.impacto_cbs_ibs_b2b else "",
                f"{s.perda_credito_fornecedores:.2f}",
                f"{s.resultado_liquido:.2f}",
                f"{s.variacao_vs_atual * 100:.1f}%"
                    if s.variacao_vs_atual is not None else "",
                s.recomendacao,
            ])
    print(f"  CSV exportado: {filepath}")


def exportar_json(params: Parametros, cenarios: List[ResultadoCenario],
                  filepath: str):
    """Exporta parâmetros e cenários para JSON."""
    data = {
        "meta": {
            "titulo": "Simulador de Impacto CBS/IBS — Simples Nacional",
            "empresa": "VIVAZ TECNOLOGIA LTDA",
            "gerado_em": datetime.now().isoformat(),
        },
        "parametros": asdict(params),
        "cenarios": [asdict(s) for s in cenarios],
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  JSON exportado: {filepath}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  CLI
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def parse_args():
    ap = argparse.ArgumentParser(
        description="Simulador de Impacto CBS/IBS — Simples Nacional",
        epilog="Exemplo: %(prog)s --receita-mensal 40000 --csv relatorio.csv",
    )

    g = ap.add_argument_group("Parametros de receita")
    g.add_argument("--receita-mensal", type=float, metavar="R$",
                   help="Receita Bruta Mensal (default: 35460)")
    g.add_argument("--receita-anual", type=float, metavar="R$",
                   help="Receita Anual Projetada (default: 1544067.13)")

    g = ap.add_argument_group("Perfil de clientes e contratos")
    g.add_argument("--b2b", type=float, metavar="0-1",
                   help="%% Clientes B2B (default: 0.58)")
    g.add_argument("--clausula-cbs", type=float, metavar="0-1",
                   help="%% Contratos com clausula CBS (default: 0.80)")

    g = ap.add_argument_group("Aliquotas")
    g.add_argument("--das", type=float, metavar="0-1",
                   help="Aliquota DAS Efetiva (default: 0.243)")
    g.add_argument("--cbs", type=float, metavar="0-1",
                   help="Aliquota CBS Simples (default: 0.03)")
    g.add_argument("--ibs-mun", type=float, metavar="0-1",
                   help="Aliquota IBS Municipal (default: 0.009)")
    g.add_argument("--ibs-est", type=float, metavar="0-1",
                   help="Aliquota IBS Estadual (default: 0.1328)")

    g = ap.add_argument_group("Fornecedores e compras")
    g.add_argument("--compras", type=float, metavar="R$",
                   help="Total Compras Anuais (default: 442358.75)")
    g.add_argument("--fornecedores-sem-credito", type=float, metavar="0-1",
                   help="%% Fornecedores sem credito (default: 0.30)")

    g = ap.add_argument_group("Projecoes")
    g.add_argument("--crescimento", type=float, metavar="0-1",
                   help="Taxa crescimento receita a.a. (default: 0.0385)")

    g = ap.add_argument_group("Exportacao")
    g.add_argument("--csv", metavar="ARQUIVO",
                   help="Exportar relatorio para CSV")
    g.add_argument("--json", metavar="ARQUIVO",
                   help="Exportar relatorio para JSON")

    ap.add_argument("--sem-cor", action="store_true",
                    help="Desativar cores ANSI no terminal")

    return ap.parse_args()


def main():
    args = parse_args()

    if args.sem_cor or not sys.stdout.isatty():
        Cor.desativar()

    # Build parameters from defaults + CLI overrides
    params = Parametros()
    overrides = {
        "receita_mensal":           "receita_bruta_mensal",
        "receita_anual":            "receita_anual_projetada",
        "b2b":                      "pct_clientes_b2b",
        "clausula_cbs":             "pct_contratos_clausula_cbs",
        "das":                      "aliquota_das_efetiva",
        "cbs":                      "aliquota_cbs_simples",
        "ibs_mun":                  "aliquota_ibs_municipal",
        "ibs_est":                  "aliquota_ibs_estadual",
        "compras":                  "total_compras_anuais",
        "fornecedores_sem_credito": "pct_fornecedores_sem_credito",
        "crescimento":              "taxa_crescimento_receita",
    }
    for arg_name, param_name in overrides.items():
        val = getattr(args, arg_name, None)
        if val is not None:
            setattr(params, param_name, val)

    # Run simulation
    sim = SimuladorCBS(params)
    cenarios = sim.simular()

    # Console report (always)
    relatorio_console(params, cenarios)

    # File exports (optional)
    if args.csv:
        exportar_csv(cenarios, args.csv)
    if args.json:
        exportar_json(params, cenarios, args.json)


if __name__ == "__main__":
    main()
