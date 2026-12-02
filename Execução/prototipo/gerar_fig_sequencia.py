"""Figuras de arquitetura e de sequencia do prototipo, no estilo das Figuras 1 e 2
(matplotlib, fontes 9/10, paleta das cinco categorias, 300 dpi)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

SAIDA = sys.argv[1]
CORES = {"nao_executa": "#8c8c8c", "invalida": "#b22222", "sem_mudanca": "#d9c27a",
         "sem_ganho": "#7fa7c9", "otimizada": "#2d6a4f"}
CINZA = "#f2f2f2"
BORDA = "#444444"
AZUL = "#e8eef4"
VERDE = "#e6f0ea"
VERM = "#b22222"


def caixa(ax, x, y, w, h, texto, fc=CINZA, fs=6.3, bold=False, ec=BORDA, lw=0.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012", fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.3)


def grupo(ax, x, y, w, h, titulo, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.006", fc=fc, ec=BORDA, lw=0.8))
    ax.text(x + w / 2, y + h - 0.035, titulo, ha="center", va="center", fontsize=8.5, fontweight="bold")


def seta(ax, p, q, cor=BORDA, ls="-", style="-|>", lw=0.9):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=8, lw=lw, color=cor, linestyle=ls, shrinkA=0, shrinkB=0))


def rotulo(ax, x, y, texto, fs=6, cor=BORDA, ha="center", va="center", it=False):
    ax.text(x, y, texto, ha=ha, va=va, fontsize=fs, color=cor, style="italic" if it else "normal",
            bbox=dict(fc="white", ec="none", pad=0.5), linespacing=1.25)


# ---------------------------------------------------------------- sequencia
fig, ax = plt.subplots(figsize=(6.3, 4.9))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
atores = [("Protótipo", 0.10), ("Modelo", 0.30), ("Validador", 0.50), ("PostgreSQL", 0.70), ("Tabela resultado", 0.90)]
for nome, x in atores:
    caixa(ax, x - 0.085, 0.935, 0.17, 0.05, nome, fc=CINZA, fs=7.2, bold=True)
    ax.plot([x, x], [0.935, 0.03], color="#999999", lw=0.8, ls=(0, (3, 3)))
X = dict(atores)


def msg(y, a, b, texto, n=None, cor=BORDA, ls="-", fs=6.6):
    xa, xb = X[a], X[b]
    seta(ax, (xa, y), (xb, y), cor=cor, ls=ls)
    ax.text((xa + xb) / 2, y + 0.008, texto, ha="center", va="bottom", fontsize=fs, color=cor, bbox=dict(fc="white", ec="none", pad=0.4))
    if n is not None:
        ax.text(min(xa, xb) - 0.012, y, str(n), ha="right", va="center", fontsize=6.5, fontweight="bold")


def saida(y, texto, cor, x=0.99):
    w = 0.085
    ax.add_patch(FancyBboxPatch((x - w, y - 0.018), w, 0.036, boxstyle="round,pad=0.003", fc=cor, ec="none"))
    ax.text(x - w / 2, y, texto, ha="center", va="center", fontsize=5.2, linespacing=1.1,
            color="black" if cor == CORES["sem_mudanca"] else "white")


def nota(y, a, texto, fs=6.4):
    ax.text(X[a], y, texto, ha="center", va="center", fontsize=fs, style="italic", bbox=dict(fc="white", ec=BORDA, lw=0.5, pad=1.5))


msg(0.885, "Protótipo", "PostgreSQL", "lê o catálogo: esquema e número de linhas; na C3, EXPLAIN da original", 1)
msg(0.845, "PostgreSQL", "Protótipo", "esquema, tamanhos e plano, como texto", ls=(0, (3, 2)))
nota(0.805, "Protótipo", "monta o prompt da fase (C0 a C3)")
msg(0.765, "Protótipo", "Modelo", "prompt (texto)", 2)
msg(0.725, "Modelo", "Protótipo", "SQL reescrito (texto); tempo de inferência registrado", ls=(0, (3, 2)))
msg(0.685, "Protótipo", "Validador", "original e reescrita", 3)
nota(0.645, "Validador", "idêntica à original?  sim →")
saida(0.645, "sem mudança", CORES["sem_mudanca"])
msg(0.600, "Validador", "PostgreSQL", "EXPLAIN da reescrita", 4)
msg(0.565, "PostgreSQL", "Validador", "erro de sintaxe, objeto inexistente...  →", ls=(0, (3, 2)))
saida(0.565, "não executa", CORES["nao_executa"])
msg(0.520, "Validador", "PostgreSQL", "executa original e reescrita por inteiro (limite de 5 min)", 5)
msg(0.485, "PostgreSQL", "Validador", "duas tabelas de resultado", ls=(0, (3, 2)))
nota(0.445, "Validador", "mesmas linhas?  (multiconjunto, igualdade exata)  não →")
saida(0.445, "inválida por\nresultado", CORES["invalida"])
msg(0.400, "Validador", "PostgreSQL", "custo estimado das duas (EXPLAIN)", 6)
msg(0.365, "PostgreSQL", "Validador", "custo total do plano", ls=(0, (3, 2)))
nota(0.325, "Validador", "custo menor?  não →  válida sem ganho   |   sim →  otimizada")
saida(0.325, "otimizada", CORES["otimizada"])
msg(0.280, "Validador", "Tabela resultado", "grava prompt, reescrita, verificações e custos", 7)

ax.add_patch(FancyBboxPatch((0.02, 0.06), 0.96, 0.17, boxstyle="round,pad=0.005", fc="white", ec=BORDA, lw=0.7, ls=(0, (3, 2))))
ax.text(0.03, 0.215, "Depois, em lote, sem nenhum modelo carregado (medição de tempo, complemento)", ha="left", va="center", fontsize=7, fontweight="bold")
msg(0.165, "Validador", "PostgreSQL", "1 aquecimento de cada consulta, descartado; 5 pares intercalados em ordem alternada", 8)
msg(0.125, "PostgreSQL", "Validador", "tempos; razão = original ÷ reescrita; mediana das 5 razões; mais rápida se ≥ 1,15", ls=(0, (3, 2)))
msg(0.085, "Validador", "Tabela resultado", "grava a razão mediana", 9)

fig.tight_layout(pad=0.2)
fig.savefig(f"{SAIDA}/fig_sequencia.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("ok")
