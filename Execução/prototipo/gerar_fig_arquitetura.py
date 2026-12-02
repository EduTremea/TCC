"""Figura de arquitetura em pipeline horizontal, no estilo das Figuras 1 e 2."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

SAIDA = sys.argv[1]
CORES = {"nao_executa": "#8c8c8c", "invalida": "#b22222", "sem_mudanca": "#d9c27a",
         "sem_ganho": "#7fa7c9", "otimizada": "#2d6a4f"}
CINZA, BORDA, AZUL, VERDE, VERM = "#f2f2f2", "#444444", "#e8eef4", "#e6f0ea", "#b22222"


def caixa(ax, x, y, w, h, titulo, corpo="", fc=CINZA, ft=7.2, fb=5.9, ec=BORDA, corpo_y=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012", fc=fc, ec=ec, lw=0.8))
    if corpo:
        ax.text(x + w / 2, y + h - 0.045, titulo, ha="center", va="center", fontsize=ft, fontweight="bold")
        cy = corpo_y if corpo_y is not None else y + (h - 0.07) / 2
        ax.text(x + w / 2, cy, corpo, ha="center", va="center", fontsize=fb, linespacing=1.3)
    else:
        ax.text(x + w / 2, y + h / 2, titulo, ha="center", va="center", fontsize=ft, fontweight="bold")


def seta(ax, p, q, cor=BORDA, ls="-", style="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=8, lw=0.9, color=cor, linestyle=ls, shrinkA=0, shrinkB=0))


def rot(ax, x, y, t, fs=5.8, cor=BORDA):
    ax.text(x, y, t, ha="center", va="center", fontsize=fs, color=cor, linespacing=1.2, bbox=dict(fc="white", ec="none", pad=0.4))


fig, ax = plt.subplots(figsize=(6.3, 3.2))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

Y, H = 0.56, 0.30
caixa(ax, 0.01, Y, 0.12, H, "Consulta\noriginal", "SQL lenta,\nsubmetida pelo\ndesenvolvedor", fc="white", ft=6.8, fb=5.6)
caixa(ax, 0.17, Y, 0.20, H, "Prompt (texto)", "instrução +\ncontexto da fase:\nC0 nada · C1 esquema e\ntamanhos · C2 catálogo ·\nC3 plano do EXPLAIN", fc=AZUL, ft=6.8, fb=5.6)
caixa(ax, 0.41, Y, 0.20, H, "Modelo de linguagem", "llama3.2 (3B), llama3 (8B):\nOllama, CPU, local\nGPT-4o: API\numa chamada, sem histórico,\ntemperatura 0", fc="white", ft=6.8, fb=5.6)
caixa(ax, 0.67, Y, 0.32, H, "Validador", "1. executa?  (EXPLAIN, limite de 5 min)\n2. mesmas linhas?  (linha a linha)\n3. custo estimado menor?", fc=VERDE, ft=6.8, fb=5.6, corpo_y=Y + 0.165)

cats = [("não\nexecuta", CORES["nao_executa"]), ("inválida por\nresultado", CORES["invalida"]), ("sem\nmudança", CORES["sem_mudanca"]),
        ("válida\nsem ganho", CORES["sem_ganho"]), ("otimizada", CORES["otimizada"])]
x0, wch, gap = 0.680, 0.0575, 0.003
for i, (t, c) in enumerate(cats):
    ax.add_patch(FancyBboxPatch((x0 + i * (wch + gap), Y + 0.02), wch, 0.052, boxstyle="round,pad=0.002", fc=c, ec="none"))
    ax.text(x0 + i * (wch + gap) + wch / 2, Y + 0.046, t, ha="center", va="center", fontsize=4.4, linespacing=1.1,
            color="black" if c == CORES["sem_mudanca"] else "white")

seta(ax, (0.13, Y + H / 2), (0.17, Y + H / 2))
seta(ax, (0.37, Y + H / 2), (0.41, Y + H / 2))
seta(ax, (0.61, Y + H / 2), (0.67, Y + H / 2))
ax.text(0.64, Y + H / 2 + 0.02, "reescrita", ha="center", va="bottom", fontsize=5)
ax.text(0.64, Y + H / 2 - 0.02, "(texto)", ha="center", va="top", fontsize=5)

caixa(ax, 0.17, 0.04, 0.82, 0.22, "PostgreSQL 14 em contêiner Docker",
      "base controlada (18 consultas) e TPC-H, fator de escala 1 (4 consultas)\ntabela resultado: prompt, reescrita, verificações, custos e tempos", fc="white", ft=6.8, fb=5.6)
seta(ax, (0.27, 0.26), (0.27, Y), ls=(0, (2, 2)))
rot(ax, 0.27, 0.41, "contexto extraído\ndo catálogo\n(sem linhas de dado)", fs=5.2)
seta(ax, (0.725, Y), (0.725, 0.26))
seta(ax, (0.765, 0.26), (0.765, Y))
ax.text(0.78, 0.445, "executa original e\nreescrita; EXPLAIN;\ngrava o resultado", ha="left", va="center", fontsize=5.2, linespacing=1.2)
ax.text(0.90, 0.335, "só a otimizada volta\ncomo proposta ao\ndesenvolvedor", ha="center", va="center", fontsize=5.2, style="italic", linespacing=1.2)
ax.plot([0.51, 0.51], [Y, 0.26], color=VERM, lw=0.9, ls=(0, (2, 2)))
ax.text(0.51, 0.41, "✕", ha="center", va="center", fontsize=8, color=VERM, fontweight="bold", bbox=dict(fc="white", ec="none", pad=0.3))
ax.text(0.523, 0.41, "o modelo não tem\nconexão com o banco", ha="left", va="center", fontsize=5.2, color=VERM, linespacing=1.15)

fig.tight_layout(pad=0.2)
fig.savefig(f"{SAIDA}/fig_arquitetura.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("ok")
