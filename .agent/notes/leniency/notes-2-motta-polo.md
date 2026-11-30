# Notes: Motta & Polo, "Leniency Programs and Cartel Prosecution"

Source read in full: `Artigos/trabalho/2 - Leniency Programs and Cartel Prosecution.pdf` (37 PDF pages) plus the
extracted `.txt`. All equations below were checked against the rendered PDF pages and re-derived algebraically
(the PDF's fonts are not embedded, so Greek letters render as `®`=alpha, `±`=delta, `¦`=pi, `¡`=minus,
`¸`=geq, `·`=leq, `´`=equiv; reconstruction notes are flagged where relevant).

**Page convention.** "p. N" = printed page number. In this file printed pages 1–29 = PDF pages 1–29; Figures 1–6.b
are on PDF pp. 30–36 (each figure page carries its own printed number 1–7).

---

## 0. WARNING: which version this is

**The PDF in the folder is NOT the IJIO 2003 article.** It is the working-paper version, dated **"May 10, 1999"**
(p. 1; PDF metadata: created 10 June 1999, file name `cri0419991.PDF`). All page numbers in these notes refer to
the 1999 working-paper pagination (29 text pages), not to IJIO pp. 347–379. If the review cites "Motta & Polo
(2003)" with page numbers, those page numbers will be wrong unless the published PDF is obtained. Proposition and
lemma numbering, and possibly content, may differ in the published version; I could not check it.

## 1. Bibliographic data

**As printed in this PDF (p. 1):**
- Title: "Leniency Programs and Cartel Prosecution"
- Massimo Motta — European University Institute, Florence; Universitat Pompeu Fabra, Barcelona
- Michele Polo — Bocconi University and IGIER, Milan
- Date: May 10, 1999
- Acknowledgement footnote: thanks to Luis Cabral, Federico Ghezzi, Patrick Rey, Thomas Von Ungern-Sternberg,
  seminar participants at the University of Salerno and the EUI (Fiesole). Section 3.3 credited to P. Rey (fn. 23, p. 17).
- No journal, volume, or working-paper series number is printed in the file.

**Not printed in the file; from a web search (RePEc/IDEAS, EUI Cadmus), to verify before citing:**
- Published: Motta, M. and Polo, M. (2003), "Leniency programs and cartel prosecution", *International Journal of
  Industrial Organization*, 21(3), 347–379 (March 2003). https://ideas.repec.org/a/eee/indorg/v21y2003i3p347-379.html
- Working-paper versions: EUI Economics Working Paper ECO 99/23 (https://ideas.repec.org/p/eui/euiwps/eco99-23.html);
  IGIER (Bocconi) Working Paper No. 150 (https://ideas.repec.org/p/igi/igierp/150.html); CEPR Discussion Paper
  No. 2349 (https://ideas.repec.org/p/cpr/ceprdp/2349.html). Which of these this exact PDF is cannot be determined
  from the file itself.

## 2. Research question and motivation

- **Question:** what are the effects of a Leniency Program (reduced fines for firms that reveal information) on
  (i) firms' incentive to collude and (ii) their incentive to reveal, and when is the use of reduced fines optimal
  for a welfare-maximizing, budget-constrained Antitrust Authority (AA)? (abstract, p. 1; p. 2–3).
- **Two opposite effects** (p. 3): a leniency program gives firms an incentive to break collusion, but "may also have
  a pro-collusive effect, since they decrease the expected cost of misbehaviour" (abstract, p. 1).
- **Institutional motivation** (pp. 1–2):
  - DGIV special cartel unit; US Antitrust Division reallocation of resources to cartel prosecution (p. 1).
  - US: since 1978 criminal sanctions avoidable under conditions; 1993 Corporate Leniency Policy allows avoidance
    either before an investigation or if the Division "has not yet been able to prove collusion" (p. 2).
  - EU: average fines rose from below 500.000 ECU (up to mid-Eighties) to around 1.500.000 ECU in the last decade
    (p. 2, citing Furse 1995); perception that deterrence by fines alone is poor (p. 2).
  - EU 1996 Notice: 75–100% reduction before an inquiry is opened; 50–75% after an investigation started but failed
    to provide sufficient grounds; 10–50% for partial cooperation; only the first cooperating firm, and not the
    promoter/major partner (p. 2).
- **Positioning** (pp. 2–3): related to pre-trial settlement (Bebchuk, Nalebuff, Schweizer, Shavell) and
  plea-bargaining (Grossman–Katz, Reinganum); difference: those papers take guilt as exogenous and do not address
  deterrence; here deterrence and *desistence* (cartel cessation) are central (p. 3). Also related: Kobayashi (1992);
  Marshall, Meurer and Richard (1994) (fn. 10, p. 3).
- **Deliberate exclusions** (p. 3): no variable litigation costs (budget set ex ante, enforcement costs sunk); no
  wrong sentences (an investigation ends either with conviction of a guilty firm or with no evidence).
- **Preview of the main message** (p. 3–4): with limited resources the AA cannot prevent collusion ex ante; leniency
  then raises the probability of interrupting collusion ("second best"). Implicit cost: resources must be sunk in
  prosecution to make independent conviction credible, subtracted from general monitoring; if prosecution is too
  costly, full fines may become better again (p. 4).

## 3. The model (Section 2, pp. 4–13)

### 3.1 Players
- The **AA**: maximizes utilitarian welfare (producer + consumer surplus), **commits** to policy parameters (p. 4;
  fn. 11 justifies commitment by little legal discretion).
- **n identical firms** (p. 5). (Heterogeneity only in Section 4.)

### 3.2 AA's instruments and budget
- Maximum fine **F**: fixed by law; setting fines is costless, so the full fine is always set at F (p. 4).
- Reduced fine **R ≤ F** for firms revealing useful information (p. 4). R = F means no Leniency Program.
- **α**: probability of opening an investigation (general monitoring) (p. 4–5).
- **p**: probability of proving firms guilty if no firm reveals (prosecution) (p. 4–5).
- Budget constraint (eq. 1, p. 5):
$$B = w_\alpha\,\alpha + w_p\,p \qquad (1)$$
  with $w_\alpha$, $w_p$ the constant unit costs of monitoring and prosecution. Micro-foundation in fn. 13 (p. 5):
  $B = w(l_\alpha + l_p)$, $\alpha = k_\alpha l_\alpha$, $p = k_p l_p$, so $w_\alpha = w/k_\alpha$, $w_p = w/k_p$; the
  authors claim decreasing marginal productivity (concave budget line, convex budget set) would not alter the
  conclusions (fn. 13, p. 5; fn. 26, p. 20).
- Firms know α, p and the budget constraint (p. 5).
- Fines are pure transfers to the general government budget, redistributed without distortion, and cannot fund the
  AA (p. 5). AA problem: choose $(R,\alpha,p)$ (p. 5).

### 3.3 Profits and the supergame
- Per-period profits $\pi_N < \pi_M < \pi_D$ (Nash, collusive/monopoly, deviation) (p. 5).
- Deviation triggers Nash reversion forever: deviator gets $\pi_D + \delta\pi_N/(1-\delta)$ (p. 5). This is the grim
  trigger strategy; the authors note the continuum of repeated-game equilibria and that firms need coordination to
  select the fully collusive outcome (fn. 14, p. 6).
- Collusion is **perfectly observed by the AA** but must be proved with "hard" information (p. 5); hence the AA
  never investigates non-colluding firms (p. 6).
- Evidence from **a single firm suffices to convict all** cartel members (fn. 12, p. 4).
- Firms decide **once and for all at t = 1** whether to collude or deviate (p. 6). Fn. 15 (p. 6): deviating later
  would mean having already paid/expected fines, so initial deviation is more attractive and the constraint more
  stringent; authors say the more complex alternative gives the same qualitative results.

### 3.4 Timing, benchmark regime (p. 6; game tree Figure 1, PDF p. 30)
- **t = 0:** AA sets $R,\alpha,p$, observed by all. R granted to any cooperating firm *even after* the investigation
  is opened.
- **t = 1:** firms collude or deviate; per-period payoff realized.
- **t = 2:** AA opens an investigation with probability α. If not opened, firms get their per-period profits. If
  opened, firms **simultaneously** decide whether to reveal; if at least one reveals, all are proved guilty:
  revealers pay R, others F. If nobody reveals, guilt is proved with probability p. If not proved guilty, firms
  "will never be investigated again in the future"; if proved guilty, "they will behave non-cooperatively forever
  in the future" (p. 6).
- **t > 2:** if no investigation yet, with probability α an inquiry opens, and so on (p. 6).

### 3.5 Revelation subgame — Lemma 1 (p. 7; proof p. 25)
Payoffs in the revelation game (proof, p. 25): reveal → $\pi_N/(1-\delta) - R$ regardless of others; not reveal while
someone reveals → $\pi_N/(1-\delta) - F$; nobody reveals → (eq. 15, p. 25)
$$p\left(\frac{\pi_N}{1-\delta}-F\right)+(1-p)\frac{\pi_M}{1-\delta}. \qquad (15)$$
Critical locus (eq. 2, p. 7):
$$1-\frac{(1-p)(\pi_M-\pi_N)}{pF-R}\equiv\tilde\delta(p,F,R) \qquad (2)$$
**Lemma 1** (p. 7): Provided an investigation has been opened, an equilibrium in which all firms reveal always
exists. If (1) $pF<R$, or (2) $pF\ge R$ and $\delta\ge\tilde\delta(p,F,R)$, an equilibrium in which no firm reveals
also exists, and it Pareto dominates the revelation equilibrium.
- Check: non-revelation is a best reply iff $(1-p)(\pi_M-\pi_N)\ge(1-\delta)(pF-R)$, which gives (2).
- $\tilde\delta$ passes through the upper-right corner $(p,\delta)=(1,1)$ and rotates left as R falls or F rises
  (p. 7).
- The non-revelation equilibrium is sustained only by **future collusive rents** $(1-p)(\pi_M-\pi_N)/(1-\delta)$.

### 3.6 Collusion decision — eqs. (3), (4), Proposition 2 (pp. 7–8; proof pp. 25–26)
Value just before an investigation may open:
- If firms will reveal (proof, p. 25): $\Pi_R=\alpha\left(\frac{\pi_N}{1-\delta}-R\right)+(1-\alpha)(\pi_M+\delta\Pi_R)$, so
  $$V_{CR}=\pi_M+\delta\Pi_R=\frac{\pi_M+\delta\alpha\left(\frac{\pi_N}{1-\delta}-R\right)}{1-\delta(1-\alpha)}.$$
- If firms will not reveal (proof, p. 26):
  $$V_{CNR}=\frac{\pi_M\left(1+\frac{\delta\alpha(1-p)}{1-\delta}\right)+\delta\alpha p\left(\frac{\pi_N}{1-\delta}-F\right)}{1-\delta(1-\alpha)}.$$
- Deviation: $V_D=\pi_D+\delta\pi_N/(1-\delta)$.

$\delta_{NC}(\alpha,p,F)$ solves $V_{CNR}=V_D$ (eq. 3, p. 7):
$$\frac{\pi_M\left(1+\frac{\delta\alpha(1-p)}{1-\delta}\right)+\delta\alpha p\left(\frac{\pi_N}{1-\delta}-F\right)}{1-\delta(1-\alpha)}=\pi_D+\frac{\delta\pi_N}{1-\delta} \qquad (3)$$
$\delta_{CR}$ from $V_{CR}\ge V_D$ (eq. 4, p. 7; eq. 16, p. 25):
$$\frac{\pi_D-\pi_M}{(1-\alpha)(\pi_D-\pi_N)-\alpha R}\equiv\delta_{CR}(\alpha,R) \qquad (4)$$
(re-derived: $V_{CR}\ge V_D \iff \delta[(1-\alpha)(\pi_D-\pi_N)-\alpha R]\ge\pi_D-\pi_M$.)

**Proposition 2** (p. 8), for given $(F,R,\alpha,p)$:
- if $\delta_{CR}(\alpha,R)\le\delta<\tilde\delta(p,F,R)$: firms collude and reveal if monitored (**CR**);
- if $\delta\ge\max\{\delta_{NC}(\alpha,p,F),\tilde\delta(p,F,R)\}$: collude and do not reveal (**CNR**);
- if $\delta<\min\{\delta_{NC}(\alpha,p,F),\delta_{CR}(\alpha,R)\}$: do not collude (**NC**).
(The relation sign between $\delta$ and $\tilde\delta$ in the first bullet is lost in the PDF font; "<" follows from
Lemma 1 and the proof's Case 1, "$\delta<\tilde\delta$", p. 25.)

Equilibrium selection built into Prop. 2: when $\delta\ge\tilde\delta$ the Pareto-dominant no-revelation equilibrium is
assumed to be played (Case 2 of the proof, p. 26).

Comments in the text (pp. 8–9):
- $\delta_{CR}$ does not depend on p (flat in Figure 2.a) since p is irrelevant when firms reveal (p. 8).
- For $\alpha=0$ or $p=0$: $\delta_{NC}=\delta_{CR}=(\pi_D-\pi_M)/(\pi_D-\pi_N)$, the "textbook" critical discount
  factor (p. 8). Positive α, p, higher F raise the critical factor (p. 8–9).
- Lower R lowers $\delta_{CR}$: "a generous Leniency Policy might stimulate ex-ante collusion" (p. 8).
- With $R=F$, firms never reveal; outcomes set by $\delta_{NC}$ alone (p. 8).
- Two effects of introducing leniency (Figure 2.a, PDF p. 31; text p. 9): **area (1)**, between the dotted part of
  $\delta_{NC}$ and the line $\delta_{CR}$: NC under full fines becomes CR under leniency (adverse, pro-collusive
  effect); **area (2)**, between the dotted part of $\delta_{NC}$ and $\tilde\delta$: CNR becomes CR (collusion
  breaks down as soon as monitored instead of only after a successful complete investigation).
- Fn. 16 (p. 9): if the leniency program were **unanticipated**, collusion would break down in all of (1)+(2) with
  no adverse effect.

### 3.7 Loci in policy space $(\alpha,p)$ — eqs. (5)–(10) (pp. 9–10)
Reveal if monitored iff (eq. 5, p. 9):
$$p\ \ge\ \frac{\pi_M-\pi_N+R(1-\delta)}{\pi_M-\pi_N+F(1-\delta)}=\tilde p(\delta,R,F) \qquad (5)$$
Collude anticipating revelation iff (eq. 6, p. 10):
$$\alpha\ \le\ \frac{\pi_M-\pi_D+\delta(\pi_D-\pi_N)}{\delta(\pi_D-\pi_N+R)}=\alpha_{CR}(\delta,R) \qquad (6)$$
Collude anticipating no revelation iff (eq. 7, p. 10):
$$\alpha\ \le\ \frac{(1-\delta)[\pi_M-\pi_D+\delta(\pi_D-\pi_N)]}{\delta[pF(1-\delta)+p(\pi_M-\pi_N)+\pi_D(1-\delta)-\pi_M+\delta\pi_N]}=\alpha_{NC}(\delta,p,F) \qquad (7)$$
(All three re-derived from (2)–(4); the inequality signs in (6)–(7) are invisible in the PDF and follow from the
derivation and the phrase "Firms would prefer to collude ... if".)

Regions (eqs. 8–10, p. 10), as printed:
$$A_{NC}=\{(\alpha,p)\in[0,1]^2\mid\alpha\ge\max\{\alpha_{NC}(p),\alpha_{CR}\}\}\quad(8)$$
$$A_{CNR}=\{(\alpha,p)\in[0,\tilde p]\times[0,1]\mid\alpha<\alpha_{NC}(p)\}\quad(9)$$
$$A_{CR}=\{(\alpha,p)\in[0,\alpha_{CR}]\times[\tilde p,1]\}\quad(10)$$
(Note: in (9) the interval order is inconsistent with the $(\alpha,p)$ ordering — $\tilde p$ bounds p, not α. A
notational slip in the WP.)

Text (p. 10): with $R=F$ only NC and CNR exist; with $R<F$, $\tilde p<1$ and CR occurs for $\alpha<\alpha_{CR}$,
$p>\tilde p$; $\alpha_{NC}(\tilde p)=\alpha_{CR}$; $R=0$ gives the widest CR region; the adverse effect reappears as a
non-empty intersection of $A_{NC}|_{R=F}$ and $A_{CR}|_{R<F}$. If $\delta<(\pi_D-\pi_M)/(\pi_D-\pi_N)$, then
$\alpha_{NC}<0$ and $\alpha_{CR}<0$: NC is the only outcome (p. 10). Figure 2.b (PDF p. 32).

**Proposition 3** (pp. 10–11): given $\pi_M,\pi_D$: if $(\alpha,p)\in A_{NC}$ there is a unique SPE with NC; if in
$A_{CNR}$, a unique SPE with CNR; if in $A_{CR}$, a unique SPE with CR. If $R=F$, $A_{CR}$ is empty.
(The "unique" claim relies on the Pareto selection in the revelation subgame from Lemma 1/Prop. 2.)

### 3.8 Welfare (p. 11)
$K=DWL/(1-\delta)$: discounted deadweight loss = net social benefit from preventing collusion. Welfare gains:
$$W_{NC}=K\ >\ W_{CR}=\frac{\alpha K}{1-\delta(1-\alpha)}\ >\ W_{CNR}=\frac{\alpha pK}{1-\delta(1-\alpha)}.$$
Iso-welfare curves: in $A_{CNR}$, $\alpha=\overline W_{CNR}(1-\delta)/(pK-\delta\overline W_{CNR})$, decreasing and convex
(p. 11); in $A_{CR}$, $\alpha=(1-\delta)\overline W_{CR}/(K-\delta\overline W_{CR})$, horizontal (p. 11). The iso-welfare
curve is discontinuous at $\tilde p$, jumping up from $A_{CR}$ to $A_{CNR}$ (p. 11); $W_{CNR}=W_{CR}$ at $p=1$ (fn. 17).
Upper intercept of $\alpha_{NC}(p)$ at $\alpha=1$ (p. 11):
$$\frac{\overline W_{CNR}}{K}=\frac{\delta(\pi_D-\pi_N)-(\pi_D-\pi_M)}{\delta(F(1-\delta)+\pi_M-\pi_N)}\equiv\hat p,\qquad\alpha_{NC}(\hat p)=1.$$
Non-convexity is handled by "convexifying": a line through the discontinuity point
$(\alpha=(1-\delta)W_{CR}/(K-\delta W_{CR}),\ p=\tilde p)$ tangent to the CNR iso-welfare curve defines the locus
$e(W_{CNR})$ and the subset $E_{CNR}\subset A_{CNR}$ to its left (p. 12; Figure 3, PDF p. 33).

### 3.9 Equilibrium concept
Subgame perfect equilibrium of the supergame played by firms after the AA commits (p. 5, p. 7, p. 10), with Nash
equilibria of the simultaneous revelation stage (Lemma 1), Pareto selection among them, and grim-trigger (Nash
reversion) punishments. The AA is a Stackelberg leader (commitment), solving a constrained welfare maximization.

## 4. Main results

### Proposition 4 — optimal policy, homogeneous cartels (pp. 12–13; proof pp. 26–27)
- If the budget line is above or on the $\alpha_{NC}(p)$ curve: implement **NC** at a tangency between budget line
  and $\alpha_{NC}(p)$; the set of possible equilibrium policies is $E_{NC}=\{(\alpha,p)\mid p\in[0,1],\alpha=\alpha_{NC}(p)\}$.
  Here $R=F$, since fine discounts would shrink $A_{NC}$ (proof, p. 27).
- If the budget line is below $\alpha_{NC}(p)$: implement CR or CNR.
  - **CR:** set $R=0$, $p=\tilde p$, α on the budget line: $E_{CR}=\{(\alpha,p)\mid\alpha\in[0,\alpha_{CR}],p=\tilde p\}$.
    Proof: CR welfare depends only on α, so minimize p (= $\tilde p$, lowest with $R=0$) and set
    $\alpha=B/w_\alpha-(w_p/w_\alpha)\tilde p$ (p. 27).
  - **CNR:** tangency between budget line and an iso-welfare curve.
- If the budget line is tangent to an iso-welfare curve in $E_{CNR}$: CNR is optimal; otherwise CR (p. 13).

Interpretation (pp. 12–13): as the budget shrinks, two sequences are possible: NC → CNR (steep budget line, NC
tangency near $E_{CNR}$) or, for flatter budget lines, **NC → CR → CNR**. With a large budget, leniency is harmful
(induces collusion-and-revelation where full fines deter). Below $A_{NC}$, ex-ante deterrence is impossible and it
is optimal to grant **maximum discounts** ($R=0$) on the $\tilde p$ vertical locus: leniency is a cheaper way of
proving and interrupting collusion. The implicit cost is sinking resources into prosecution to keep $p=\tilde p$
credible; with still lower budgets too little is left for monitoring and the AA abandons the program for CNR (p. 13).

### Section 3.1 — fine reductions only before an inquiry opens (pp. 13–15)
Timing (p. 14): at the beginning of t = 2 firms simultaneously choose whether to reveal (getting R); if no firm
reveals, the AA opens an investigation with probability α and proves guilt with probability p; game restarts if no
investigation. Fn. 19: allowing revelation before investigation in any period would not change the results.
- Value of not revealing when others do not (p. 14):
$$\Pi^{nr}=\alpha\left[p\left(\frac{\pi_N}{1-\delta}-F\right)+(1-p)\frac{\pi_M}{1-\delta}\right]+(1-\alpha)(\pi_M+\delta\Pi^{nr})$$
$$\Rightarrow\ \Pi^{nr}=\frac{\alpha p\left(\frac{\pi_N}{1-\delta}-F\right)+[1-\delta+\alpha(\delta-p)]\frac{\pi_M}{1-\delta}}{1-\delta(1-\alpha)}$$
  (bracket reconstructed: coefficient of $\pi_M/(1-\delta)$ is $\alpha(1-p)+(1-\alpha)(1-\delta)=1-\delta+\alpha(\delta-p)$.)
- $\Pi^{nr}$ exceeds the post-investigation non-revelation payoff, so non-revelation is "more likely"; $\tilde\delta$
  moves right (p. 14).
- **CR never exists** under this rule: colluding while expecting revelation gives
  $V_c=\pi_M+\delta(\pi_N/(1-\delta)-R)$, deviating gives $V_d=\pi_D+\delta\pi_N/(1-\delta)$; since $\pi_D>\pi_M$ and
  $R\ge0$, $V_c<V_d$ (p. 15). Reason: "nothing new happens" between the collusion decision and the revelation
  decision (p. 15).
- **Conclusion:** leniency should also cover revelation after the industry is put under monitoring (p. 15).
  Consistent with US experience: one corporation per month vs one per year after 1993 (Antitrust Division 1994,
  p. 15). EU regulation "should be widened" (p. 15).
- Fn. 22 (p. 15): taken literally, revealers should always get $R=0$; but cooperation is modelled as binary, while in
  reality information quality is continuous and tuning reductions to it makes sense.

### Section 3.2 — only the first comer gets the reduction (pp. 16–17)
- Same game; when all reveal, each is first with probability $1/n$, so the expected payoff is (eq. 11, p. 16):
$$\frac{\pi_N}{1-\delta}-\frac{R+(n-1)F}{n} \qquad (11)$$
- A firm deviating from no-revelation gets R for sure, so the no-revelation condition is still $\delta\ge\tilde\delta$
  (p. 16); no-revelation, when it exists, still Pareto dominates (p. 16).
- Collusion-with-revelation threshold (eq. 12, p. 16):
$$\delta\ \text{vs}\ \frac{\pi_D-\pi_M}{(1-\alpha)(\pi_D-\pi_N)-\alpha\frac{R+(n-1)F}{n}}\equiv\delta^{I}_{CR} \qquad (12)$$
  **Typo in the WP:** the text says firms "abstain from collusion iff" and prints "≥". By analogy with (4) and the
  statement $\delta_{CR}<\delta^I_{CR}$ "the region of parameters that induce firms to abstain from collusion is
  larger", the correct reading is: abstain iff $\delta<\delta^I_{CR}$ (collude-and-reveal iff $\delta\ge\delta^I_{CR}$).
- $\delta_{CR}<\delta^I_{CR}$ (p. 16; Figure 4, PDF p. 34). Intuition: expected reduction is smaller when all reveal,
  but the same for a firm cheating on non-revealing partners; the rule "partially reduce[s] the ex-ante incentive to
  collusion without reducing the power of the program in making firms denounce a cartel after an inquiry is
  opened" (p. 17).

### Section 3.3 — only a specific firm gets the reduction (p. 17; suggested by P. Rey, fn. 23)
- Ex-ante rule identifies a single eligible firm, "firm 1" (e.g. the firm in the smallest city, last in
  alphabetical order, fn. 24). Revelation condition unchanged ($\delta<\tilde\delta$ → firm 1 denounces).
- Non-entitled firms collude iff (eq. 13): $\delta\ge\dfrac{\pi_D-\pi_M}{(1-\alpha)(\pi_D-\pi_N)-\alpha F}\equiv\delta^F_{CR}$;
  firm 1 iff (eq. 14): $\delta\ge\dfrac{\pi_D-\pi_M}{(1-\alpha)(\pi_D-\pi_N)-\alpha R}$, which does not bind (p. 17).
- Ranking: $\delta^F_{CR}>\delta^I_{CR}>\delta_{CR}$ (p. 17). Fn. 25: such rules also collect more fine revenue,
  an advantage where non-distortionary transfers are unavailable (pp. 17–18).

### Section 4 — heterogeneous cartels (pp. 18–21; appendix pp. 27–29)
- With heterogeneous but commonly known payoffs inside a cartel, the binding ("decisive") firm drives the
  equilibrium; the earlier analysis covers this if the decisive agent is the same in every cartel (p. 18).
- Truly heterogeneous cartels: the AA sets one policy for many industries, cannot condition on type (p. 18).
- Simplification: **Bertrand** with constant marginal costs, $\pi_N=0$, $\pi_D=n\pi_M$; type $=\pi_M\in[\underline\pi_M,\overline\pi_M]$
  with known distribution $g(\pi_M)$ (p. 18). Standard critical factor $\delta^*=(n-1)/n$ (p. 18).
- Loci (p. 19):
$$\alpha_{CR}=\frac{\pi_M(1-n+n\delta)}{\pi_M n\delta}=\frac{\delta-\delta^*}{\delta},\qquad
\alpha_{NC}(p)=\frac{(1-\delta)n(\delta-\delta^*)\pi_M}{\delta[pF(1-\delta)+\pi_M(p-n(\delta-\delta^*))]},\qquad
\tilde p=\frac{\pi_M}{\pi_M+F(1-\delta)}$$
  The last two increase in $\pi_M$; $\alpha_{CR}$ is above $\alpha_{NC}$ at $p=1$ (p. 19). (Note: the printed
  $\alpha_{CR}$ and $\tilde p$ are the $R=0$ versions; with $R>0$, $\alpha_{CR}$ would depend on $\pi_M$.)
- Five regions (Figure 5, PDF p. 35): A all CNR, $W_A=\frac{\alpha p}{1-\delta+\alpha\delta}E(K)$; B all CR,
  $W_B=\frac{\alpha}{1-\delta+\alpha\delta}E(K)$; E all NC, $W_E=E(K)$; C low types CR and high types CNR (threshold
  $\pi^C_M$ with $\tilde p(\pi_M^C)=p$); D low types NC and high types CNR (threshold $\pi^D_M$ on its $\alpha_{NC}$
  curve) (p. 19):
$$W_C=\frac{\alpha}{1-\delta+\alpha\delta}\int_{\underline\pi_M}^{\pi_M^C}K(\pi_M)g(\pi_M)d\pi_M+\frac{\alpha p}{1-\delta+\alpha\delta}\int_{\pi_M^C}^{\overline\pi_M}K(\pi_M)g(\pi_M)d\pi_M$$
$$W_D=\int_{\underline\pi_M}^{\pi_M^D}K(\pi_M)g(\pi_M)d\pi_M+\frac{\alpha p}{1-\delta+\alpha\delta}\int_{\pi_M^D}^{\overline\pi_M}K(\pi_M)g(\pi_M)d\pi_M$$
  With $R=F$ only A, D, E exist (p. 19).
- **Lemma 6** (p. 27): all policy combinations in E give the same welfare; iso-welfare curves replicate $\alpha_{NC}$ shapes in A and
  D, horizontal in B, decreasing in C.
- **Lemma 7** (p. 28): with $R<F$, iso-welfare curves through A-C-B are continuous and kinked at the A and B
  boundaries (steeper in C); those through D-C-B shift discontinuously right from D to C. Fn. 30: concavity in C
  depends on $g$; concave case assumed, convex "left to the reader".
- **Lemma 8** (p. 29): if the $R=0$ iso-welfare curve passes A-C-B, leniency is always optimal; if it lies in D-C-B,
  leniency is optimal only in a subset of C and B.
- **Proposition 5** (p. 20; Figure 6.b, PDF p. 36): budget line through E → NC for all types at tangency with the
  highest type's $\alpha_{NC}$; through D and tangent in $E^{NC}_{CNR}$ → no fine reduction, CNR-NC mix; through A
  and tangent in $E_{CNR}$ → CNR for all; through C and tangent in $E^{CR}_{CNR}$ → CNR-CR mix; otherwise → CR for
  all types with p equal to the highest type's $\tilde p$.
- Comparative statics in $w_p$ (pp. 20–21): low $w_p$ → full deterrence; higher $w_p$ → CNR-NC with no reduction
  (discounts would move low types NC → CR, pro-collusive effect dominates); then leniency for all types (CR); then
  CNR-CR; finally $E_{CNR}$, program abandoned.

### When leniency only before vs. also after an investigation
Only-before is strictly inferior: it cannot sustain a collude-and-reveal outcome at all and makes non-revelation
more likely (pp. 14–15); the authors recommend equal applicability before and after (p. 23).

### Welfare/deterrence vs. ex-post desistence trade-off
Three effects (summarized p. 21, p. 22): (i) **pro-welfare**: more effective ex-post desistence (cartel breaks at
the first investigation); (ii) **pro-collusive**: lower expected sanction raises ex-ante incentive to collude (and
reveal) instead of abstaining; (iii) **resource cost**: prosecution must be kept at $p=\tilde p$, reducing monitoring
α and hence the frequency of desistence. Full fines when the budget deters ex ante; leniency (with $R=0$) in an
intermediate budget range; full fines again (CNR) when prosecution is very costly or the budget very small.

### Numerical illustrations
**None.** The paper has no numerical examples or calibrations; results are analytical and graphical (Figures 1–6.b).
The only numbers are institutional: ECU fine averages (p. 2), EU reduction bands (p. 2, p. 15, p. 23), US
applications (one/year → one/month, p. 15; "approximately two per month", p. 23), EC cases (none in 1997, four in
1998, p. 23), Tate & Lyle received only a 50% reduction in British Sugar (p. 23).

## 5. Extensions and robustness
- Section 3.1: pre-investigation-only leniency (pp. 13–15). Fn. 19: revelation allowed in every period — same result.
- Section 3.2: first-comer only (pp. 16–17).
- Section 3.3: specific-firm-only (p. 17).
- Section 4: heterogeneous cartels with unobserved types, Bertrand (pp. 18–21; Lemmas 6–8, pp. 27–29).
- Robustness claims made in footnotes (not proved): deviation at any $t>1$ gives the same qualitative results
  (fn. 15, p. 6); decreasing returns in enforcement would not alter conclusions (fn. 13, p. 5; fn. 26, p. 20).
- Policy discussion (pp. 22–23): EC discretion undermines certainty; "continuous and complete co-operation"
  condition too strict (Tate & Lyle example); civil liability problem (fn. 28: Commission decision can found a
  damages action; US firms can use a consent decree).

## 6. Limitations

### Acknowledged by the authors
- "despite the simple setting" (p. 22).
- Collusion decided once at t = 1 (fn. 15, p. 6).
- Cooperation is binary and one firm's evidence convicts all (fn. 12, p. 4; fn. 22, p. 15).
- Linear enforcement technology (fn. 13, p. 5).
- Multiplicity of repeated-game equilibria; coordination on full collusion assumed (fn. 14, p. 6).
- No litigation costs, no judicial errors (p. 3).
- AA commitment assumed (p. 4, fn. 11).
- Concavity of iso-welfare curves in region C assumed (fn. 30, p. 28).
- Leniency does not shield from civil damages in the EU, reducing incentives (fn. 28, p. 23) — mentioned only as a
  policy remark, **not modelled**.

### Additional limitations (mine)
1. **No private damages in the model.** Fines are the only sanction and are pure transfers. Damages (and
   multiplied damages for non-cooperators) change both revelation and collusion conditions; fn. 28 itself flags
   the issue.
2. **Full leniency ($R=0$) is a corner artefact** of linearity and binary evidence; the authors concede this (fn. 22).
3. **Equilibrium selection doing heavy lifting.** "Uniqueness" in Prop. 3 rests on assuming the Pareto-dominant
   no-revelation equilibrium is played whenever it exists. Reveal-reveal is always an equilibrium (Lemma 1); if it
   were selected, leniency would break every investigated cartel regardless of p. Payoff dominance vs. risk
   dominance is not discussed.
4. **Grim trigger / Nash reversion** as the only punishment; no optimal penal codes, no renegotiation. Deviation is
   only a pure price deviation at t = 1; a "deviate-and-report" strategy (the deviator also denouncing) is excluded
   by construction (an initial deviator never joined the cartel). Later literature (e.g. Spagnolo; Aubert, Rey and
   Kovacic) builds on exactly this.
5. **Absorbing states.** Acquitted cartels are "never investigated again" and convicted ones compete "forever"
   (p. 6) — no recidivism, no re-formation.
6. **Perfect observability of collusion by the AA** (p. 5) means investigations are never wasted on innocent
   industries; α is a pure rate of hitting cartels.
7. **Symmetric firms** in Sections 2–3; heterogeneity in Section 4 is across cartels, single-dimensional (Bertrand
   ties gains from collusion and deviation), and firms within a cartel still have complete information. It is not a
   Bayesian game among firms; the AA faces a distribution of types it cannot screen.
8. **Lump-sum fine F vs. profit flows**: F does not scale with cartel duration or gains; R and F are exogenous
   amounts, not percentages of turnover or overcharge.
9. **Pre-investigation result (CR impossible)** depends on nothing stochastic happening between t = 1 and t = 2; with
   evolving evidence or exogenous shocks to cartel value, pre-investigation leniency can matter (later literature).
10. **Specific-firm rule (3.3)** ignores legal/equal-treatment feasibility and assumes all firms can identify the
    entitled firm; also, if firm 1's constraint (14) is slack, the cartel could restructure membership.
11. **Welfare accounting**: $W_{CR}$ and $W_{CNR}$ are written from the investigation stage; the t = 1 collusive
    period's deadweight loss is not explicitly discounted in (relative to $W_{NC}=K$). Minor, but worth checking if
    the review reproduces the welfare comparison.
12. **Typos/inconsistencies in the WP**: the "≥" in eq. (12) with "abstain iff"; interval order in (9); $\alpha_{CR}$
    in Section 4 stated as type-independent but only for $R=0$.

## 7. Course concepts used (Tadelis-based course)
- **Infinitely repeated games, discounting**, stage-game Nash equilibrium as punishment (Tadelis ch. 10–11).
- **Grim trigger** (Nash reversion forever) — p. 5.
- **Critical discount factor** $(\pi_D-\pi_M)/(\pi_D-\pi_N)$ ("textbook", p. 8) and its antitrust-adjusted versions
  $\delta_{NC}$, $\delta_{CR}$, $\delta^I_{CR}$, $\delta^F_{CR}$; Bertrand $\delta^*=(n-1)/n$ (p. 18).
- **Subgame perfect equilibrium** (pp. 5, 7, 10), backward induction from the revelation stage to the collusion
  stage to the AA's choice.
- **Simultaneous-move static game** inside the supergame (revelation game, Lemma 1): multiple Nash equilibria,
  weakly dominant revelation when others reveal, **Pareto dominance** as selection criterion; prisoner's-dilemma
  flavour.
- **Commitment / Stackelberg leader** (AA moves first and commits).
- **Recursive values** for stationary continuation payoffs ($\Pi_R$, $\Pi_{NR}$, $\Pi^{nr}$).
- **Bayesian/incomplete information** only loosely: in Section 4 the *policy maker* faces unobserved types (screening
  is ruled out); firms play complete-information games. Not a Bayesian Nash equilibrium analysis.
- Not used: mixed strategies, mechanism design (explicitly a fixed-rule policy), signalling.

## 8. What the student group's model can borrow, and where it differs

Student model (as described): two cartel members, one-shot (static or sequential) leniency race under CADE rules —
leniency only for the first; TCC settlement with 30–50% discount for the second; double civil damages for
non-signatories; tie-break 1/2.

**Can borrow directly**
- **The revelation subgame of Lemma 1** (p. 7) as the template for the race: simultaneous reveal/not-reveal after an
  investigation opens, conviction of all if one reveals (fn. 12), probability p of independent conviction otherwise.
- **The 1/2 tie-break** is exactly M&P's first-comer rule with $n=2$ (eq. 11, p. 16): "every firm is ex-ante the
  first one to disclose information to the AA with probability $1/n$". With $n=2$: expected fine when both reveal
  $=(R+F)/2$. Citable precedent for the coin-flip assumption.
- **The insight that the no-revelation equilibrium needs future collusive rents**: $(1-p)(\pi_M-\pi_N)$ in (2). In a
  purely one-shot race without continuation value this term vanishes and revealing becomes (weakly) dominant
  whenever $pF>R$ — the group's prisoner's-dilemma result is the $\delta\to$ "no future rents" limit of Lemma 1.
- **The pro-collusive vs. desistence trade-off** (pp. 3, 8–9, 21) as the framing for any welfare discussion, and
  §3.2's result that restricting the discount to the first comer reduces the ex-ante pro-collusive effect without
  weakening ex-post revelation incentives.
- **Post-investigation leniency** (§3.1): CADE accepts leniency applications while an investigation may already be
  under way; M&P give the theoretical case for that.
- **Equilibrium-selection discussion**: the group should state which equilibrium of the race it selects when two
  exist; M&P use Pareto dominance (Lemma 1).

**Differs on**
1. **Static/sequential one-shot race vs. infinitely repeated game.** M&P embed the race in a supergame with grim
   trigger; the collusion decision and the critical discount factors have no counterpart in a one-shot race. If the
   group wants a cartel-stability statement, it needs M&P's eqs. (3)–(4)/(12), not just the race.
2. **Reduced fine for the second reporter (TCC).** M&P give the second reporter the **full fine F** (§3.2) — and in
   their model the second firm's evidence has no value (one firm's evidence convicts all, fn. 12). A 30–50%
   discount for the second has no informational rationale inside M&P; it is a pure order-of-arrival rebate. In the
   student version, the "both reveal" expected fine becomes $\tfrac12[R+(1-d)F]$ with $d\in[0.3,0.5]$, instead of
   $\tfrac12(R+F)$; this weakens M&P's §3.2 mechanism (it restores part of the pro-collusive effect of a generous
   program), i.e. it moves $\delta^I_{CR}$ back toward $\delta_{CR}$.
3. **Damages.** M&P have none; doubling damages for non-signatories adds a sanction that only non-cooperators bear,
   so it raises the cost of not revealing (pushes $\tilde\delta$ up / $\tilde p$ down — revelation more likely) and
   also raises the expected cost of colluding. My adaptation of Lemma 1 (not in the paper), with single damages
   $D$ for signatories and $2D$ for non-signatories, $R_1$ the first reporter's fine:
   no-revelation equilibrium iff
   $p(F+2D)\le R_1+D$ (one-shot, no future rents), or, with M&P's continuation rents,
   $\delta\ge1-\dfrac{(1-p)(\pi_M-\pi_N)}{p(F+2D)-(R_1+D)}$.
   (Exact CADE treatment of damages for leniency/TCC signatories should be checked against the group's source.)
4. **Leniency for the first only, full immunity.** M&P's benchmark gives R to *every* revealer; only §3.2 matches
   "first only". M&P's optimal $R=0$ coincides with full immunity for the first, but under their binary-evidence
   assumption.
5. **Sequential race.** M&P's revelation stage is simultaneous; if the student model is sequential (one firm moves
   first, observed), the tie-break disappears and the first mover's decision is a backward-induction problem not
   covered by M&P.
6. **AA side.** M&P endogenize (α, p) through a budget; the student model presumably takes enforcement as given. The
   group can cite M&P for why p must stay above a threshold ($\tilde p$) for leniency to bite ("no firm would reveal
   if it expects that the AA is unable to prove them guilty", p. 22).

## 9. Quotable sentences (verbatim; ligature "fi" restored from the extraction)

1. "since a Leniency Program allows firms to pay reduced fines, it may have ex-ante a pro-collusive effect,
   decreasing the expected cost of anticompetitive behaviour." (p. 3)
2. "Hence, in a second best perspective, fine reductions may be desirable because they allow to better implement
   ex-post desistence from collusion." (p. 3)
3. "In other words, a generous Leniency Policy might stimulate ex-ante collusion." (p. 8)
4. "Our analysis reveals that if Leniency Programs are to be effective in breaking down cartels, they should be
   extended to benefit firms which reveal after the industry is put under monitoring." (p. 15)
5. "Hence, collusion becomes less likely because the firms excluded from the program find it less appealing to
   engage in a cartel which includes a likely cheater." (p. 17)
6. "Hence, if the resources available to the AA are sufficient to prevent collusion using full fines, Leniency
   Programs should not be used." (p. 21)
7. "The optimal scheme requires maximum fine reductions and a shift of resources from prosecution to monitoring."
   (p. 21)
8. "A fixed amount of resources, however, must be committed in any case to make independent prosecution a credible
   threat, since no firm would reveal if it expects that the AA is unable to prove them guilty." (pp. 21–22)
9. "then the program should be as generous and certain as possible with the firms which provide fresh evidence that
   establishes the existence of a cartel." (p. 22)
