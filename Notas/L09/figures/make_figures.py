"""Figures for Lecture 9 (mechanism design and screening). Taught unit (slides Aula/Lecture09.pdf).

Run from anywhere:  python Notas/L09/figures/make_figures.py
Writes L09-*.png beside this file. Sources, cited per figure: the slides (frames 17, 22, 26-32),
Tadelis (2013) Ch. 14 pp. 288-299, Cabral (2017) Exercise 6.15 p. 153 (answers asserted in
Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py). The screening numbers at alpha_H = 1/4
and 1/2 are an illustration on the slides' cost and types, not a slide number.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from _figstyle import C, apply, save

from fractions import Fraction as Fr

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

apply()

TL, TH = 1.0, 2.0                      # slides frame 27: theta_L = 1, theta_H = 2, c(q) = q^2/2


def menu(aH, tL=TL, tH=TH, k=1.0):
    """Optimal screening menu with c(q) = k q^2/2 (slides frame 31 FOCs, corner q_L = 0)."""
    aL = 1 - aH
    qH = tH / k
    qL = max(0.0, (tL - aH / aL * (tH - tL)) / k)
    pL = tL * qL
    pH = tH * qH - (tH - tL) * qL
    prof = aH * (pH - k * qH ** 2 / 2) + aL * (pL - k * qL ** 2 / 2)
    full = aH * tH ** 2 / (2 * k) + aL * tL ** 2 / (2 * k)
    return dict(qL=qL, pL=pL, qH=qH, pH=pH, rent=(tH - tL) * qL, profit=prof, full=full)


# ---------------------------------------------------------------- 1. revelation principle
def box(ax, xy, w, h, text, col, fc="white", fs=9.5):
    ax.add_patch(FancyBboxPatch((xy[0] - w / 2, xy[1] - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec=col, lw=1.6))
    ax.text(xy[0], xy[1], text, ha="center", va="center", fontsize=fs, color=C["ink"])


def arrow(ax, a, b, col, label="", off=(0, 7)):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, shrinkA=2, shrinkB=2))
    if label:
        ax.annotate(label, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), xytext=off, textcoords="offset points",
                    ha="center", fontsize=9, color=col)


def first_price_direct(report, theta, n_grid=2001):
    """Expected payoff of a bidder with value theta who reports `report` to the direct mechanism built
    from the first-price auction with 2 bidders, values U[0,1], equilibrium bid s*(t) = t/2:
    the designer bids s*(report) for him; he wins iff report > rival's true value (prob = report)."""
    return report * (theta - report / 2)


def revelation():
    """Tadelis Fig. 14.1 (p. 292) and the computer-program argument (p. 294; slides frame 22)."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.6, 4.6), gridspec_kw=dict(width_ratios=[1, 1.25]))
    for a in (a1, a2):
        a.set_axis_off(); a.set_xlim(0, 10); a.set_ylim(0, 6)
    # left: Fig. 14.1
    T, A, Y = (1.2, 1.4), (5, 1.4), (8.8, 4.6)
    box(a1, T, 1.9, 0.9, r"types $\theta\in\Theta$", C["ref"])
    box(a1, A, 2.2, 0.9, r"actions $(a_1,\ldots,a_n)$", C["main"])
    box(a1, Y, 1.9, 0.9, r"outcomes $Y$", C["good"])
    arrow(a1, (T[0], T[1] + 0.5), (Y[0] - 1.0, Y[1]), C["hi"], r"choice rule $f(\theta)$ (wanted)", (-35, 10))
    arrow(a1, (T[0] + 0.95, T[1]), (A[0] - 1.1, A[1]), C["main"], r"$s^*(\theta)$ (BNE)", (0, -16))
    arrow(a1, (A[0] + 0.6, A[1] + 0.45), (Y[0] - 0.2, Y[1] - 0.45), C["good"], r"$g(a)$", (14, -6))
    a1.text(5, 5.6, r"$\Gamma$ implements $f$:  $g(s^*(\theta))=f(\theta)$ for all $\theta$",
            ha="center", fontsize=10.5, color=C["ink"])
    a1.set_title("A mechanism implementing $f$ (Tadelis Fig. 14.1, p. 292)")
    # right: the program argument
    y1, y2 = 4.3, 1.5
    a2.text(0.1, 5.5, r"Indirect $\Gamma$: each player runs her own program", fontsize=10, color=C["main"])
    box(a2, (1.0, y1), 1.4, 0.8, r"$\theta_i$", C["ref"])
    box(a2, (3.7, y1), 2.3, 0.8, r"program $s_i^*(\cdot)$", C["main"])
    box(a2, (6.4, y1), 1.2, 0.8, r"$a_i$", C["main"])
    box(a2, (8.7, y1), 1.6, 0.8, r"$g(a)$", C["good"])
    arrow(a2, (1.7, y1), (2.55, y1), C["ink"]); arrow(a2, (4.85, y1), (5.8, y1), C["ink"])
    arrow(a2, (7.0, y1), (7.9, y1), C["ink"])
    a2.text(0.1, 2.7, r"Direct $\Gamma^*$: the designer runs every program", fontsize=10, color=C["good"])
    box(a2, (1.0, y2), 1.4, 0.8, r"report $\hat\theta_i$", C["ref"])
    a2.add_patch(FancyBboxPatch((2.4, y2 - 0.75), 7.3, 1.5, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=C["grid"], ec=C["good"], lw=1.6, ls="--"))
    a2.text(6.05, y2 + 0.48, "designer's computer", ha="center", fontsize=9, color=C["good"])
    box(a2, (3.7, y2 - 0.1), 2.0, 0.7, r"$s_i^*(\hat\theta_i)$", C["main"])
    box(a2, (6.6, y2 - 0.1), 1.3, 0.7, r"$g(\cdot)$", C["good"])
    box(a2, (8.75, y2 - 0.1), 1.5, 0.7, r"$f(\hat\theta)$", C["good"])
    arrow(a2, (1.7, y2), (2.7, y2 - 0.1), C["ink"]); arrow(a2, (4.7, y2 - 0.1), (5.95, y2 - 0.1), C["ink"])
    arrow(a2, (7.25, y2 - 0.1), (8.0, y2 - 0.1), C["ink"])
    a2.text(5, 0.15, r"lying to the program cannot help: $s_i^*$ was already a best reply $\Rightarrow$ truth is a BNE",
            ha="center", fontsize=9.5, color=C["warn"])
    a2.set_title("The revelation principle: import the programs (Tadelis p. 294)")
    save(fig, "L09-revelation-principle")
    # worked check used in note 05: first-price auction wrapped as a direct mechanism
    grid = np.linspace(0, 1, 2001)
    for theta in (0.3, 0.6, 0.9):
        assert abs(grid[np.argmax(first_price_direct(grid, theta))] - theta) < 1e-3
    return True


# ---------------------------------------------------------------- 2. complete information
def benchmark():
    """Slides frames 26-27: q(theta) solves theta = c'(q) = q; (1,1) and (2,4); H takes (1,1)."""
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    q = np.linspace(0, 3, 301)
    ax.plot(q, TL * q, color=C["warn"], label=r"L's zero-utility line $p=\theta_L q$")
    ax.plot(q, TH * q, color=C["main"], label=r"H's zero-utility line $p=\theta_H q$")
    piL, piH = 0.5, 2.0                                  # theta^2/2 at the optimum
    ax.plot(q, q ** 2 / 2 + piL, color=C["warn"], ls=":", lw=1.4, label=r"iso-profit $p=q^2/2+\pi$")
    ax.plot(q, q ** 2 / 2 + piH, color=C["main"], ls=":", lw=1.4)
    ax.plot(q, TH * q - 1, color=C["hi"], ls="--", lw=1.5, label=r"H's indifference line through $(1,1)$: $u_H=1$")
    ax.plot([1], [1], "o", color=C["warn"], ms=8); ax.annotate(r"$(q_L,p_L)=(1,1)$", (1, 1), (8, -14), textcoords="offset points", color=C["warn"])
    ax.plot([2], [4], "o", color=C["main"], ms=8); ax.annotate(r"$(q_H,p_H)=(2,4)$", (2, 4), (-92, 6), textcoords="offset points", color=C["main"])
    ax.annotate("", (1.05, 1.1), (1.9, 3.85), arrowprops=dict(arrowstyle="-|>", color=C["hi"], lw=1.4))
    ax.text(1.62, 2.1, "H prefers L's offer:\n$2\\cdot1-1=1>0$", color=C["hi"], fontsize=9.5)
    ax.set(xlim=(0, 3), ylim=(0, 6), xlabel="quantity $q$", ylabel="total price $p$",
           title=r"Complete information: personalised offers, $c(q)=q^2/2$, $\theta_L=1$, $\theta_H=2$")
    ax.legend(loc="upper left", fontsize=8.8)
    save(fig, "L09-full-info-benchmark")
    assert (TH * 1 - 1) == 1 and (TH * 2 - 4) == 0      # H's utility from (1,1) and from (2,4)
    return True


# ---------------------------------------------------------------- 3. optimal menu
def screening_menu():
    """Slides frames 30-32 on the illustrative alpha_H = 1/4: menu (2/3, 2/3), (2, 10/3)."""
    m = menu(0.25)
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    q = np.linspace(0, 3, 301)
    ax.plot(q, TL * q, color=C["warn"], label=r"IR$_L$ binds: L on $p=\theta_L q$")
    ax.plot(q, TH * q, color=C["ref"], lw=1.3, label=r"H's zero-utility line $p=\theta_H q$")
    ax.plot(q, TH * q - m["rent"], color=C["main"], ls="--", label=r"IC$_H$ binds: H's line through L's item, $u_H=2/3$")
    ax.plot([1, 2], [1, 4], "o", mfc="none", mec=C["ref"], ms=8, label="complete-information offers")
    ax.plot([m["qL"]], [m["pL"]], "o", color=C["warn"], ms=9)
    ax.plot([m["qH"]], [m["pH"]], "o", color=C["good"], ms=9)
    ax.annotate(r"$(q_L^*,p_L^*)=(\frac23,\frac23)$", (m["qL"], m["pL"]), (8, -16), textcoords="offset points", color=C["warn"])
    ax.annotate(r"$(q_H^*,p_H^*)=(2,\frac{10}{3})$", (m["qH"], m["pH"]), (10, -14), textcoords="offset points", color=C["good"])
    ax.annotate("", (2, 4), (2, m["pH"]), arrowprops=dict(arrowstyle="<->", color=C["hi"], lw=1.4))
    ax.text(2.06, 3.62, r"rent $(\theta_H-\theta_L)q_L^*=\frac23$", color=C["hi"], fontsize=9.5)
    ax.annotate("", (m["qL"], 0.25), (1, 0.25), arrowprops=dict(arrowstyle="-|>", color=C["warn"], lw=1.4))
    ax.text(0.62, 0.32, r"$q_L$ cut from 1 to $\frac23$", color=C["warn"], fontsize=9)
    ax.set(xlim=(0, 3), ylim=(0, 6), xlabel="quantity $q$", ylabel="total price $p$",
           title=r"Optimal menu with private information ($\alpha_H=1/4$, illustrative)")
    ax.legend(loc="upper left", fontsize=8.8)
    save(fig, "L09-screening-menu")
    assert abs(m["qL"] - 2 / 3) < 1e-12 and abs(m["pH"] - 10 / 3) < 1e-12 and abs(m["rent"] - 2 / 3) < 1e-12
    assert abs(m["profit"] - 2 / 3) < 1e-12 and abs(m["full"] - 7 / 8) < 1e-12
    return m


# ---------------------------------------------------------------- 4. distortion vs alpha_H
def distortion():
    """q_L*(alpha_H) = max(0, 1 - alpha_H/(1 - alpha_H)); exclusion for alpha_H >= theta_L/theta_H = 1/2."""
    a = np.linspace(0.001, 0.95, 600)
    ms = [menu(x) for x in a]
    qL = np.array([m["qL"] for m in ms]); prof = np.array([m["profit"] for m in ms])
    full = np.array([m["full"] for m in ms]); rent = a * np.array([m["rent"] for m in ms])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.4, 4.3))
    for ax in (a1, a2):
        ax.axvspan(0.5, 0.95, color=C["warn"], alpha=0.08)
        ax.axvline(0.5, color=C["warn"], lw=1, ls="--")
    a1.plot(a, np.full_like(a, 2.0), color=C["good"], label=r"$q_H^*=2$ (no distortion at the top)")
    a1.plot(a, np.ones_like(a), color=C["ref"], ls=":", label=r"efficient $q_L=1$")
    a1.plot(a, qL, color=C["warn"], label=r"$q_L^*=\max\{0,\ 1-\alpha_H/\alpha_L\}$")
    a1.plot([0.25], [2 / 3], "o", color=C["warn"]); a1.annotate(r"$\alpha_H=\frac14$: $q_L^*=\frac23$", (0.25, 2 / 3), (6, -16), textcoords="offset points", color=C["warn"])
    a1.text(0.53, 1.25, "exclusion:\nL is not served", color=C["warn"], fontsize=9.5)
    a1.set(xlim=(0, 0.95), ylim=(-0.05, 2.3), xlabel=r"share of high types $\alpha_H$", ylabel="quantity",
           title="Downward distortion of the low type")
    a1.legend(loc="center left", fontsize=8.6)
    a2.plot(a, full, color=C["ref"], ls=":", label="complete information (all surplus)")
    a2.plot(a, prof, color=C["good"], label="optimal menu, private information")
    a2.plot(a, rent, color=C["hi"], label=r"expected rent $\alpha_H(\theta_H-\theta_L)q_L^*$")
    a2.plot([0.25, 0.25], [2 / 3, 7 / 8], "o", color=C["good"])
    a2.annotate(r"$\frac23$ vs $\frac78$", (0.25, 2 / 3), (6, -14), textcoords="offset points", color=C["good"])
    a2.annotate(r"$\alpha_H=\frac12$: profit 1", (0.5, 1.0), (6, -14), textcoords="offset points", color=C["warn"])
    a2.set(xlim=(0, 0.95), ylim=(0, 2.0), xlabel=r"share of high types $\alpha_H$", ylabel="per buyer",
           title="Profit, rent and the cost of private information")
    a2.legend(loc="upper left", fontsize=8.6)
    save(fig, "L09-distortion-vs-alpha")
    m = menu(0.5)
    assert m["qL"] == 0 and m["pH"] == 4 and abs(m["profit"] - 1) < 1e-12 and abs(m["full"] - 1.25) < 1e-12
    assert np.all(np.diff(qL) <= 1e-12)                      # q_L falls with alpha_H
    return True


# ---------------------------------------------------------------- 5. VCG: Vickrey and Clarke
def clarke(theta_hat, i):
    """Clarke pivot tax for player i in a binary public project: build iff sum of reports >= 0;
    u_j(build) = theta_j, u_j(not) = 0 (Tadelis p. 298)."""
    build = sum(theta_hat) >= 0
    others = [t for j, t in enumerate(theta_hat) if j != i]
    build_wo = sum(others) >= 0
    return build, (sum(others) if build else 0) - (sum(others) if build_wo else 0)


def vcg():
    """Tadelis Example 14.3 (p. 298): the pivot mechanism for one object is the second-price auction;
    the Clarke tax in a public project (illustrative values 6, -3, -2)."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.4, 4.3))
    v, rival = 0.7, 0.4                                    # illustrative value and highest rival bid
    b = np.linspace(0, 1, 1001)
    a1.plot(b, np.where(b > rival, v - rival, 0), color=C["good"], label="second price = Clarke pivot: pay $\\max_{j\\neq i}\\hat\\theta_j$")
    a1.plot(b, np.where(b > rival, v - b, 0), color=C["warn"], label="first price: pay your bid")
    a1.axvline(v, color=C["main"], ls="--", lw=1.2); a1.text(v + 0.01, -0.2, r"truth $b=\theta_i=0.7$", color=C["main"], fontsize=9)
    a1.axvline(rival, color=C["ref"], ls=":", lw=1.2); a1.text(rival + 0.01, 0.42, "highest rival\nbid 0.4", color=C["ref"], fontsize=9)
    a1.set(xlim=(0, 1), ylim=(-0.35, 0.65), xlabel="bid $b$", ylabel="bidder's payoff",
           title="One object: the pivot mechanism is Vickrey's auction")
    a1.legend(loc="upper left", fontsize=8.6)
    th = [6, -3, -2]
    r = np.linspace(-10, 10, 2001)
    pay = []
    for x in r:
        build, m1 = clarke([x, th[1], th[2]], 0)
        pay.append((th[0] if build else 0) + m1)
    pay = np.array(pay)
    a2.plot(r, pay, color=C["good"], label=r"player 1's payoff $u_1+m_1$ against her report")
    a2.axvline(6, color=C["main"], ls="--", lw=1.2); a2.text(6.2, 0.35, r"truth $\hat\theta_1=6$", color=C["main"], fontsize=9)
    a2.axvline(5, color=C["ref"], ls=":", lw=1.2); a2.text(5.1, -1.0, "pivotal from\n$\\hat\\theta_1\\geq5$", color=C["ref"], fontsize=9)
    a2.text(-9.5, 1.55, "build iff $\\sum_j\\hat\\theta_j\\ge0$; at the truth player 1 is pivotal\n"
            "and pays the externality $-(-3-2)=5$: net $6-5=1$", fontsize=9, color=C["ink"])
    a2.set(xlim=(-10, 10), ylim=(-1.5, 2.3), xlabel=r"player 1's report $\hat\theta_1$", ylabel="payoff",
           title=r"Clarke pivot, public project $\theta=(6,-3,-2)$ (illustrative)")
    a2.legend(loc="lower right", fontsize=8.6)
    save(fig, "L09-vcg-pivot")
    assert clarke([6, -3, -2], 0) == (True, -5) and clarke([6, -3, -2], 1) == (True, 0)
    assert pay.max() == 1 and pay[np.argmin(abs(r - 6))] == 1     # truth attains the maximum
    return True


# ---------------------------------------------------------------- 6. non-linear pricing (Cabral 6.15)
def nonlinear():
    """Cabral Exercise 6.15 (p. 153), answers from check_I_L09.py: profit 3/8, 9/16, 5/8; total
    surplus 9/16, 45/64, 11/16 per consumer (so part (d) fails from (b) to (c))."""
    prof = [Fr(3, 8), Fr(9, 16), Fr(5, 8)]
    ts = [Fr(9, 16), Fr(45, 64), Fr(11, 16)]
    # independent recomputation: demand k(1 - p), k = 1, 2, MC = 0, equal numbers
    TS = lambda k, p: Fr(k) * (1 - p * p) / 2
    assert ts == [(TS(1, Fr(1, 2)) + TS(2, Fr(1, 2))) / 2, (TS(1, Fr(1, 4)) + TS(2, Fr(1, 4))) / 2,
                  (TS(1, Fr(1, 2)) + TS(2, Fr(0))) / 2]
    labels = ["(a) linear price\n$p=\\frac12$", "(b) one two-part tariff\n$p=\\frac14,\\ f=\\frac{9}{32}$",
              "(c) menu of two tariffs\n$(\\frac12,\\frac18)$ and $(0,\\frac78)$"]
    x = np.arange(3)
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    ax.bar(x - 0.18, [float(v) for v in prof], 0.36, color=C["main"], label="profit per consumer")
    ax.bar(x + 0.18, [float(v) for v in ts], 0.36, color=C["good"], label="total surplus per consumer")
    for i in range(3):
        ax.text(x[i] - 0.18, float(prof[i]) + 0.012, f"{prof[i]}", ha="center", fontsize=9.5, color=C["main"])
        ax.text(x[i] + 0.18, float(ts[i]) + 0.012, f"{ts[i]}", ha="center", fontsize=9.5, color=C["good"])
    ax.set_xticks(x, labels)
    ax.set(ylim=(0, 0.85), ylabel="per consumer", title="Cabral 6.15: profit rises at every step; surplus peaks at (b)")
    ax.legend(loc="upper left")
    save(fig, "L09-nonlinear-pricing")
    assert prof[0] < prof[1] < prof[2] and ts[1] > ts[2] > ts[0]
    return True


if __name__ == "__main__":
    for f in (revelation, benchmark, screening_menu, distortion, vcg, nonlinear):
        f()
    print("L09 figures written; all plotted numbers asserted.")
