# Plan: notes unit Notas/L09 (mechanism design and screening), 2026-12-02

Taught unit (slides `Aula/Lecture09.pdf`, Lecture 9, Tue Dec 1 2026). Model unit `Notas/L08/`.
Step 0 answered by the caller ("everything for Lecture 9", no questions): Full depth, equation-led,
model-curve figures, companions on, PDF yes.

## Notes (section, sources)

| File | Settles | Sources |
|---|---|---|
| L09-00-map | front door | all below |
| L09-01-designing-games | game theory in reverse; what the designer wants | slides fr. 4–5; Tadelis Ch. 14 intro p. 288 |
| L09-02-setup | players, X, types, prior, quasilinear (14.1), budget $\sum m_i\le0$, choice rule, Examples 14.1–14.2 | slides fr. 7–11; Tadelis §14.1.1–14.1.2 pp. 288–290 |
| L09-03-mechanisms-implementation | Defs 14.1–14.3, Fig. 14.1, partial vs full implementation (Remark p. 292) | slides fr. 13–17; Tadelis §14.1.3 pp. 290–292 |
| L09-04-direct-mechanisms-ic-ir | Defs 14.4–14.5, IC, IR, screening menu as direct mechanism, monotonicity | slides fr. 19–21, 23; Tadelis §14.2 p. 293 |
| L09-05-revelation-principle | Prop. 14.1 + proof (14.2)–(14.3), computer program, designer's program; worked: first-price auction wrapped as a direct mechanism | slides fr. 22–23; Tadelis pp. 293–294; MWG Prop. 14.C.2 (p. 493), 23.C.1 (p. 871), 23.D.1 (p. 884) G |
| L09-06-dominant-strategies-vcg | Def. 14.6, Prop. 14.2, Def. 14.7, Prop. 14.3, Clarke pivot, Example 14.3 = second price; budget (G) — beyond the slides | Tadelis §14.3 pp. 295–299; MWG §23.C pp. 869–883 G |
| L09-07-screening-benchmark | model, full information, two-part tariff, (1,1),(2,4) not IC | slides fr. 25–27; MWG §14.C pp. 500–501; Cabral §6.3 pp. 136–138 |
| L09-08-screening-private-info | program, constraints, Proposition, solution, FOCs, four properties, exclusion; illustrative $\alpha_H=1/4$, $1/2$ (labelled) | slides fr. 28–32; MWG §14.C G |
| L09-09-applications | versioning (Cabral §6.2 iMac pp. 131–133), two-part tariffs (NPNG p. 138), menus (pp. 139–140); real-list numbers | Cabral §6.2–6.3; real list items |
| L09-10-screening-vs-signaling | table, auctions as mechanisms, wrap-up | slides fr. 34–35; M&R pp. 156–157 |
| L09-11-formulas / -12-pitfalls / -13-python | support | — |

## Figures (figures/make_figures.py)
revelation-principle (diagram), full-info-benchmark, screening-menu, distortion-vs-alpha,
vcg-pivot, nonlinear-pricing (Cabral 6.15 bars).

## Companions
1. `companion-screening-menu.html` "The Screening Menu": $\theta_L$ 0.5–3 (0.1, def 1), $\theta_H$ 0.6–4
   (0.1, def 2), $\alpha_H$ 0.01–0.99 (0.01, def 0.25, illustrative), cost $k$ in $c=kq^2/2$ 0.5–3 (0.1, def 1;
   slides fr. 27). Answer: optimal menu; read-outs: binding constraints, rent, profit vs full info,
   DWL, exclusion and $\alpha_H^*=\theta_L/\theta_H$ landmark.
2. `companion-pivot-mechanism.html` "The Pivotal Tax": three net values $\theta_i\in[-10,10]$ (0.5) and
   player 1's report; build iff $\sum\hat\theta\ge0$; Clarke taxes, pivotal flags, budget surplus, payoff
   of player 1 vs report. Defaults (6, −3, −2), report 6, illustrative.
`companions/check_companions.py`: node vs Python at default/low/high + landmarks, sweeps, syntax.

## Verification
`check_L09.py`: executes every python block of L09-13-python.md, then runs
`Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py` (real-list numbers). Link check script
(inline), figures exist, PDF via notes_pdf.py, pdffonts.
