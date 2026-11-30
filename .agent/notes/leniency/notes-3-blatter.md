# Notes: Blatter, Emons & Sticher, "Optimal Leniency Programs when Firms Have Cumulative and Asymmetric Evidence"

Source read in full: the PDF `Artigos/trabalho/3 - Optimal Leniency Programs when Firms Have Cumulative and Asymmetric Evidence.pdf` (35 pages). Equations were checked against page renders (pp. 9, 14, 15, 16, 19, 23, 25, 26, 31, 32, 33), because the supplied .txt drops Greek letters, hats, bars and summations.
**Page convention:** the printed page number matches the PDF page number (the title page is printed "1"). "p. X" below means both.

---

## 1. Bibliographic data, as printed

- **Title:** "Optimal Leniency Programs when Firms Have Cumulative and Asymmetric Evidence" (p. 1).
- **Authors:** Marc Blatter, Winand Emons, Silvio Sticher (p. 1).
- **Header line:** "forthcoming in Review of Industrial Organization" (p. 1).
- **Date:** "July 2017" (p. 1). PDF metadata: created 18 Jul 2017 with MiKTeX pdfTeX.
- **Version:** the SSRN posting of the accepted manuscript. Every page carries the footer "Electronic copy available at: https://ssrn.com/abstract=2474998" (pp. 2–35). No working-paper series or number is printed, and there is no volume, issue or page range: it is **not** the typeset journal version. Footnote 18 (p. 11) cites an "earlier version of the paper" at the same SSRN abstract id that has general profit levels.
- **Affiliations (p. 1):** Blatter: Universität Bern, Swiss National Bank. Emons: Universität Bern, CEPR, Swiss Competition Commission. Sticher: Swiss Federal Railways. Authors' address: Departement Volkswirtschaftslehre, Universität Bern.
- **Keywords:** antitrust, cartels, deterrence, leniency, evidence. **JEL:** D43, K21, K42, L40 (p. 2).
- For the review, cite the published version (Review of Industrial Organization, 2018). Volume 52 and pages 403–427 are from memory and are **not printed in this PDF; check them before citing.**

## 2. Research question, motivation, literature

**Question.** How should an antitrust authority (AA) that wants full deterrence at minimum enforcement cost design three common leniency features: (i) minimum-evidence standards, (ii) a marker system, (iii) ringleader discrimination? The setting is one where reporting firms' evidence is *imperfect, cumulative and asymmetric* (pp. 1, 3–4).

**Motivation.** The theoretical literature typically assumes that (a) one report convicts the cartel for sure (perfect evidence), and hence (b) evidence is symmetric (p. 3). With perfect symmetric evidence "either all firms apply for leniency or no firm applies", which "is typically not observed in practice" (p. 29). The three features cannot be analysed meaningfully under perfect evidence (pp. 3, 29). The authors argue that $p_2<1$ (conviction not certain even when both firms report) is the interesting case: leniency gathers evidence, but the AA must still prove the infringement, and reporters keep their right to appeal. Examples: the Lufthansa appeal in air cargo, fn. 13; ABB and staff turnover in gas-insulated switchgear, fn. 15 (p. 10–11).

**Relation to the literature (pp. 4–6):**
- **Motta & Polo (2003):** "Our basic set-up is closest to Motta and Polo (2003)" (p. 4). The paper differs in (1) evidence; (2) its focus on deterrence rather than also "cartel desistence" (their collude-and-reveal strategy is treated only in the Appendix, fn. 19 p. 12, pp. 33); (3) the AA fully deters at minimum cost, whereas Motta–Polo's AA faces a budget constraint and may not fully deter (pp. 4–5; fn. 20 p. 12).
- **Spagnolo (2003), Aubert et al. (2006), Harrington (2008):** cited together with Motta–Polo as the base literature, which "analyzes the effects of leniency on the frequency of collusion and derives optimal fine structures" (p. 4). **Spagnolo is not discussed beyond this citation**; rewards for reporters (as opposed to fine reductions) play no role in the model.
- **Aubert et al. (2006):** imperfect evidence from another angle, because firms can destroy evidence. Here evidence is exogenous and a reporter reveals everything (p. 5; fn. 10 p. 9; fn. 25 pp. 23–24).
- **Harrington (2008):** the AA's stand-alone evidence varies over time, "However, as in all of the above-mentioned papers, a cartel is convicted for sure as soon as one member turns in" (p. 5).
- **Feess & Walzl (2010), Silbye (2010):** two firms with different amounts of evidence; the AA picks a fine schedule that decreases in the evidence provided. Blatter et al. deliberately keep the US-style **all-or-nothing** leniency ("firms either get full or no leniency at all"), because graded rules are hard to implement (p. 5).
- **Charistos & Constantatos (2016):** markers, where the AA does worse with a marker because it loses evidence (p. 5).
- **Herre et al. (2012):** a ringleader with perfect evidence; excluding it deters when firms are sufficiently symmetric. They allow side payments, so comparison is hard (pp. 5–6; fn. 28 p. 29).
- **Chen et al. (2015):** ringleader discrimination can raise or lower cartel activity. Blatter et al. find no negative effect because their firms choose quantities and reporting simultaneously (fn. 2 p. 6).
- **Claim of novelty:** "To the best of our knowledge, we are the first to analyze minimum standards of evidence formally" (p. 6), and "We have provided the first theoretical analysis of marker systems" (p. 30).
- Further cites (fn. 1 p. 4): Cyrenne 1999; Harrington & Chang 2009, 2015; Harrington 2013 (private information); Sauvagnat 2015; empirical and experimental work by Bigoni et al., Brenner 2009, Miller 2009; the survey by Spagnolo & Marvão 2016.

**Institutional background (pp. 6–7).** Six typical features: first-applicant leniency, marker, full disclosure, ongoing cooperation, ceasing the collusion, ringleader discrimination. The model follows the US: "only the first evidence-providing firm receives leniency" (p. 6). Fn. 4 (p. 6): the US gives nothing to a second reporter, whereas the EU "offers reduced leniency also to all other firms that are not first to come forward, provided that the additional information is sufficiently valuable." The time dimension of the marker (e.g. 30 days to "perfect the marker") is ignored (p. 7).

## 3. Model

### 3.1 Players and legal framework (p. 8)
- Two potentially colluding firms $i=a,b$ per industry, and an AA. The legislator sets an exogenous fine $F>0$ and **full leniency for the first reporting firm**. To get leniency a firm must provide evidence and stop colluding immediately.
- **The tie rule, which is where $F/2$ comes from (p. 8, verbatim):** "If both firms choose to report, nature determines with equal probability who is first. Accordingly, in expectation each firm obtains half the leniency. We look at the case of full leniency so that the reporting firm ends up with no fine while the non-reporting firm pays $F$; if both firms report, each of them pays in expectation $F/2$."
- AA instruments: the probability of opening an investigation $\alpha\in[0,1]$ and the investigation effort $p\in[0,1]$ (the AA's stand-alone conviction probability) (p. 8).

### 3.2 Timing (pp. 8–9, summary p. 13)
1. The legislator fixes $F$ and full leniency for the first reporter.
2. The AA announces $\alpha$ and $p$ (plus, depending on the section, a minimum standard $\hat\rho$, a marker system, or ringleader discrimination).
3. **An infinitely repeated game** follows. In each period $t=0,1,\dots$:
   - firms decide whether to communicate. Evidence exists only if both communicate (no type-I errors, fn. 8 p. 8), and "evidence dissolves at the end of the period" (p. 9);
   - the AA investigates with probability $\alpha$, which leads to the investigation or the no-investigation subgame;
   - in each subgame firms **simultaneously** choose prices (Bertrand) and whether to report ($R$) or not ($N$), **knowing whether an investigation is ongoing** (p. 9);
   - colluding firms are convicted with probability $P$.

### 3.3 Evidence and conviction probability (pp. 9–10)
$$
P=\begin{cases} p, & \text{if no firm reports;}\\ p_i, & \text{if firm } i \text{ reports, } i=a,b;\\ p_2, & \text{if both firms report.}\end{cases}
$$
$\rho_i$ = conviction probability generated by firm $i$'s stand-alone evidence. Pieces of evidence are independent (p. 9; fn. 10 justifies this with dawn raids and the AA scanning terabytes of data):
$$
p_i := 1-(1-p)(1-\rho_i),\quad i=a,b;\qquad p_2 := 1-(1-p)(1-\rho_a)(1-\rho_b).
$$
- e.g. $p_b = p+\rho_b-p\rho_b$ (p. 10).
- $p\le p_i\le p_2$, and subadditivity $p_2\le p_a+p_b$ (p. 10).
- $P=1$ iff $p=1$ or some $\rho_i=1$ (p. 10).
- **Cumulative:** the second firm's evidence raises conviction from $p_i$ to $p_2$. **Asymmetric:** WLOG $\rho_a\le\rho_b$, so $p_a\le p_b$; $b$ is the "high-evidence" firm (p. 10). Reasons given for asymmetry: diligent record-keeping (fn. 14), staff turnover (fn. 15), $b$ as the ringleader of a larger cartel (fn. 16) (pp. 10–11).
- A reporter submits all of its evidence or none (fn. 10 p. 9).

### 3.4 Market and collusion (pp. 11–12)
- Bertrand: collusive price $q_M$ gives $\pi_M$ per firm (half the monopoly profit). The punishment is grim trigger with $q_C$ = marginal cost and $\pi_C=0$. The deviator undercuts with $q_D$ and earns $\pi_D=2\pi_M$; the cheated firm earns $\underline{\pi}=0$ (p. 11). Fn. 18: the results hold for general $\underline{\pi}\le\pi_C<\pi_M<\pi_D$.
- The cartel is stable without the AA iff $\pi_M/(1-\delta)>2\pi_M \iff \delta>1/2$ (p. 11).
- **Reporting triggers punishment**, because a reporter must stop setting $q_M$ (p. 12). Firms cannot collude on the reporting strategy in the main text; the authors chose "the harshest punishment, mainly for reasons of tractability" (fn. 19 p. 12).

### 3.5 Enforcement technology and the AA's objective (p. 12)
$$
p(L,n)=\begin{cases}\gamma L/n, & \text{if } L/n\le 1/\gamma;\\ 1, & \text{otherwise,}\end{cases}\qquad \gamma>0.
$$
With efficient staffing, $\alpha p=\gamma L/N$ and the cost is $L=\alpha p N/\gamma =: C(\alpha p)$. The AA minimizes $C(\alpha p)$ subject to full deterrence (p. 13). Fn. 22: the cartel's deadweight loss is assumed to exceed enforcement cost.

### 3.6 Investigation subgame (pp. 14–16), the reduced normal form (Table 1, p. 16)

Payoffs are listed (firm $a$, firm $b$); rows are firm $a$.

| | $b$: $R$ | $b$: $N$ |
|---|---|---|
| $a$: $R$ | $-p_2F/2,\ -p_2F/2$ | $0,\ -p_aF$ |
| $a$: $N$ | $-p_bF,\ 0$ | $\pi_M-pF+\sum_{t=1}^{\infty}\delta^t(\pi_M-\alpha pF)$ for each |

- **$(R,R)$:** conviction probability $p_2$; competition forever after, so the stage payoff is 0 and the expected fine is $p_2F/2$ each (p. 14).
- **The $(R,R)$ condition.** If $b$ deviates to $N$ while $a$ reports, it pays the fine "for sure rather than with probability 1/2; in return it reduces the probability of conviction from $p_2$ to $p_a$" (p. 14). So $(R,R)$ is a Nash equilibrium of the subgame iff $p_2\le 2p_i$; with $p_a\le p_b$ this is
$$
p_2\le 2p_a \quad\text{or}\quad p\ge 1-\frac{1}{(1-\rho_a)(1+\rho_b)} =: \hat p, \tag{1}
$$
and $\hat p\le 1/2$ (p. 14).
- **$(N,N)$:** firms keep colluding. The condition is $\pi_M-pF+\sum_{t\ge1}\delta^t(\pi_M-\alpha pF)\ge 2\pi_M$, which gives
$$
p\le \frac{\pi_M(2\delta-1)}{(1-\delta+\delta\alpha)F} =: p_{N,N}(\alpha). \tag{2}
$$
(p. 15; I verified the algebra.)
- **$(R,N)$** (only the low-evidence firm $a$ reports) is played iff
$$
p_2>2p_a, \tag{3}
$$
i.e. iff $p<\hat p$. $(N,R)$ requires $p_2>2p_b$, which never holds, so $(N,R)$ is never played. Conditions (1) and (3) exclude each other, and one of them always holds (p. 15).
- **Equilibrium selection:** if (2) holds, $(N,N)$ coexists with $(R,R)$ or $(R,N)$. The authors pick the **Pareto-superior** equilibrium, which is $(N,N)$ (pp. 14–15).

**Where exactly $pF/2$ appears.** As $-p_2F/2$:
- in the $(R,R)$ cell (p. 14; Table 1 p. 16);
- in $\pi((N,N),(R,R))$ (p. 16);
- in the collude-and-reveal payoff (p. 33).

Under the marker it appears as $-p_aF/2$ / $-p_bF/2$ (p. 25). **Meaning:** a fair coin decides who is first. The first pays 0 (full leniency). The second gets **no reduction** (US rule) and pays $F$ if the cartel is convicted. Without a marker, both firms' evidence is in the file, so conviction occurs with probability $p_2$, and the expected fine is $\tfrac12\cdot 0+\tfrac12\cdot p_2F=p_2F/2$. The fine is "split" only in expectation over the order lottery; it is not shared. The probability multiplying $F/2$ is the **joint-evidence** $p_2$, not the AA's stand-alone $p$ (under the marker it is the first reporter's $p_j$).

### 3.7 No-investigation subgame and deterrence constraints (pp. 16–18; Appendix p. 31)
Ex-ante value of communicating along "no report when not investigated, $(R,R)$ when investigated":
$$
\pi((N,N),(R,R))=\sum_{t=0}^{\infty}\delta^t(1-\alpha)^t\left(-\alpha p_2F/2+(1-\alpha)\pi_M\right) \quad\text{(p. 16).}
$$
The firms stay silent in the no-investigation subgame iff $2\pi_M<\pi_M+\delta\pi(\cdot)$, i.e. $\pi((N,N),(R,R))>\pi_M/\delta$ (4). The analogue for firm $b$ along $(R,N)$ uses $-\alpha p_aF$ (5) (p. 17). The cheapest deterrence breaks the silence in the **no-investigation** subgame, i.e. it makes self-reporting before any investigation attractive (p. 18):
$$
p\ge \frac{2\pi_M(2\delta(1-\alpha)-1)-(\rho_a+\rho_b-\rho_a\rho_b)\delta\alpha F}{(1-\rho_a)(1-\rho_b)\delta\alpha F} =: p_{R,R}(\alpha), \tag{A1}
$$
$$
p\ge \frac{\pi_M(2\delta(1-\alpha)-1)-\rho_a\delta\alpha F}{(1-\rho_a)\delta\alpha F} =: p_{R,N}(\alpha). \tag{A3}
$$
(p. 31; both verified.) Note the factor 2 in (A1): it comes from the $F/2$.

Full deterrence (no leniency features):
$$
p\ge \max\{p_{N,N}(\alpha),\,p_{R,R}(\alpha),\,p_{R,N}(\alpha)\}. \tag{6}
$$
(p. 18)

### 3.8 Variants
- **Minimum-evidence standard $\hat\rho$ (Section 4, pp. 22–23).** Leniency iff the evidence is at least $\hat\rho$. If $\hat\rho<\rho_a$ the standard has no bite; $\hat\rho>\rho_b$ is equivalent to no leniency. In the relevant case $\rho_a<\hat\rho\le\rho_b$ only $b$ can obtain leniency, so $((N,N),(R,R))$ and $((N,N),(R,N))$ vanish. The AA induces the low-evidence firm $a$ to break the cartel in the no-investigation subgame:
$$
p\ge \frac{\pi_M(2\delta(1-\alpha)-1)-\rho_b\delta\alpha F}{(1-\rho_b)\delta\alpha F} =: p_{N,R}(\alpha),\qquad p\ge\max\{p_{N,N}(\alpha),p_{N,R}(\alpha)\}. \tag{7}
$$
(p. 23)
- **Marker (Section 5, pp. 24–27).** A firm learns its place in line before reporting. Conditional reporting "$R$ if marker, $N$ if not", $(R|m,N|n)=:RN$, weakly dominates $R$, and $(N|m,R|n)$ is weakly dominated by $N$. After eliminating weakly dominated strategies, only $RN$ and $N$ remain (p. 24). Under $(RN,RN)$ the conviction probability is $p_a$ or $p_b$ with equal probability, so firm $b$ gets $-p_aF/2$, and $(RN,RN)$ is always an equilibrium of the investigation subgame (p. 25). Constraint (p. 25):
$$
p\ge \frac{2\pi_M(2\delta(1-\alpha)-1)-\rho_b\delta F}{(1-\rho_b)\delta\alpha F} =: p_{RN,RN}(\alpha),\qquad p\ge\max\{p_{N,N}(\alpha),p_{RN,RN}(\alpha)\}. \tag{9}
$$
**Apparent typo:** re-deriving from (8) gives $\rho_b\delta\alpha F$ in the numerator, not $\rho_b\delta F$, by analogy with (A1), (A3) and $p_{N,R}$.
- **Ringleader discrimination (Section 6, pp. 28–29).** The high-evidence $b$ is the ringleader and is denied leniency. Constraint (p. 28):
$$
p\ge\max\{p_{N,N}(\alpha),p_{R,N}(\alpha)\}. \tag{10}
$$

## 4. Main results (precise statements)

**Proposition 1 (no features; p. 19, proof pp. 31–33).** There exist $0<\underline F<\overline F$ such that:
- a) if $F<\underline F$: $\alpha^*=(\pi_M(2\delta-1)-(1-\delta)F)/\delta F$ and $p^*=1$;
- b) if $F\ge\underline F$: $\alpha^*\in(0,1)$ and $p^*\in(0,1)$, with
  - i) for $\hat p\le 0$, $\alpha^*$ defined by $p_{N,N}(\alpha^*)=p_{R,R}(\alpha^*)$;
  - ii) for $\hat p>0$ and $F\in(\underline F,\overline F]$, $\alpha^*$ defined by $p_{N,N}(\alpha^*)=p_{R,R}(\alpha^*)$;
  - iii) for $\hat p>0$ and $F>\overline F$, $p_{N,N}(\alpha^*)=p_{R,N}(\alpha^*)$ defines $\alpha^*$.

Interpretation (pp. 19–21):
- The $(N,N)$-deterrence constraint always binds, because otherwise $\alpha=1$ with tiny $p$ would suffice, and then firms would simply not report.
- With low $F$, $p^*=1$: $p$ deters more than $\alpha$ in the investigation subgame.
- With high $F$ the AA lowers $\alpha$, and the second binding constraint comes from the no-investigation subgame.
- **Firm $b$ decides between $(R,R)$ and $(R,N)$.** Reporting raises the conviction probability by $(p_2-p_a)$ but halves $b$'s expected fine, so $b$ reports iff $p\ge\hat p$ (p. 20).
- **Role of asymmetry:** $\hat p>0$ iff $\rho_b/(1+\rho_b)>\rho_a$, i.e. $\rho_b$ is sufficiently larger than $\rho_a$ (p. 21). Raising $\rho_b$ with $\rho_a$ fixed raises $b$'s expected fine from reporting and leaves its fine from silence unchanged, so $b$ stays silent. Then $p_{R,N}(\alpha)>p_{R,R}(\alpha)$: "it is more difficult for the AA to deter cartels with asymmetric firms than cartels with symmetric firms. This case distinguishes our analysis from previous work" (p. 21).
- $C(\alpha^*p^*)$ decreases monotonically in $F$. A Becker-style legislator picks a high $F$, which lands in case iii) under asymmetry (p. 21).

**Minimum-evidence standards (Section 4; there is no numbered proposition).** With $\rho_a<\hat\rho\le\rho_b$, for $F\ge\tilde F>\underline F$ the optimum satisfies $p_{N,N}(\alpha^*)=p_{N,R}(\alpha^*)$. $p_{N,R}$ is "less stringent than both" $p_{R,R}$ and $p_{R,N}$, so "$C(\alpha^*p^*)$ is lower with the minimum standard than without" (p. 23). The mechanism: $b$ is sure to get immunity, so $a$ faces a high expected fine. Without the standard, either both pay $F/2$ when convicted, or conviction is only $p_a$ because only the low-evidence firm reports (p. 23). Caveats: the evidence must be observable and verifiable, and if the AA does not know the firms' evidence it may set the standard too high and do worse than with no standard (p. 23). Fn. 25: standards give firms an incentive to keep evidence (pp. 23–24).

**Proposition 2 (marker; p. 26, proof omitted, fn. 26).** There exists $\underline F>0$ such that:
- a) if $F<\underline F$: $\alpha^*=(\pi_M(2\delta-1)-(1-\delta)F)/\delta F$ and $p^*=1$;
- b) if $F\ge\underline F$: $\alpha^*\in(0,1)$, $p^*\in(0,1)$, with $\alpha^*$ defined by $p_{N,N}(\alpha^*)=p_{RN,RN}(\alpha^*)$.

Comparison (pp. 26–27):
- With $F<\underline F$ the costs are equal.
- $p_{R,R}<p_{RN,RN}$ whenever the latter is below 1, so in cases b)i)–ii) the marker is **more** expensive. The expected conviction probability $(p_a+p_b)/2<p_2$ because the second in line withholds its evidence.
- In case b)iii) the marker helps iff $p_{RN,RN}$ and $p_{R,N}$ intersect at some $\bar\alpha>0$; then for $\alpha^*>\bar\alpha$ the marker is beneficial, since $(p_a+p_b)/2>p_a$.
- Summary: "Deterrence is cheaper under the marker than the no-marker system if and only if $\hat p$ and $F$ are sufficiently large", i.e. with sufficiently asymmetric firms (p. 27).
- With a well-chosen minimum standard $\hat\rho\in(\rho_a,\rho_b]$ the marker is redundant: $b$ "does not need a marker to forestall being queue-jumped by firm $a$" (p. 27).

**Ringleader discrimination (Section 6).**
- (10) drops the $p_{R,R}$ constraint. Since $p_{R,N}<p_{R,R}$ when $p_{R,R}$ binds, discrimination lowers cost exactly when $p_{R,R}$ binds in Proposition 1; otherwise the cost is unchanged (p. 28).
- It is "an especially good idea if the two firms are rather symmetric in terms of evidence so that $\hat p<0$". With strong asymmetry the ringleader would not report anyway, so the rule has no effect (pp. 28–29).
- Since $p_{R,N}>p_{N,R}$, minimum-evidence standards beat ringleader discrimination (p. 29).
- Combining the two "may effectively result in no leniency at all" (p. 30).

**Optimal program (pp. 29–30).**
- Use minimum standards so that the high-evidence firm qualifies and the low-evidence firm does not.
- Use a marker iff standards are infeasible and asymmetric evidence is expected. Fn. 29: a uniform cross-industry standard may be too low in some industries.
- Ringleader discrimination helps only under near-symmetry.

**When to reward the second reporter.** **The paper never analyses it.** Leniency is all-or-nothing, and the second reporter pays the full fine (pp. 5, 6, 8; the EU contrast is fn. 4 p. 6). The following are inferences, not results of the paper:
- The second report still has value to the AA ($p_2>p_a$). The marker's cost comes entirely from losing it (pp. 26–27, 30). A reduction for the second in line would be the natural fix, but it is not modelled.
- Conversely, the minimum standard works by *denying* leniency to the low-evidence firm. Its logic is to concentrate the prize on the high-evidence firm, not to spread it.

## 5. Limitations

**Acknowledged by the authors:**
- The time dimension of the marker is ignored (p. 7).
- Firms cannot collude on reporting in the main text; the harsh punishment is chosen for tractability, and collude-and-reveal makes deterrence more expensive (fn. 19 p. 12; Appendix p. 33).
- No evidence destruction (fn. 10 p. 9; fn. 25).
- Minimum standards need verifiable evidence and knowledge of the firms' evidence (p. 23).
- Recidivism needs a dynamic cartel-formation model: "We follow here the approach taken in the literature and employ a static framework" (fn. 27 p. 28).
- Other pro-marker arguments (legal certainty, transparency, the race to the courthouse) are left for future work (p. 30).
- Graded leniency is excluded because it is hard to implement (p. 5).
- Only two firms; the "two-member model" is a "shortcut for a larger cartel" (p. 11).

**Limitations I see:**
- **Complete information.** $\rho_a,\rho_b$ are common knowledge to the firms and, for the standard, to the AA. The asymmetry is exactly the kind of thing that should be private information, which makes it a Bayesian game (compare Harrington 2013, cited in fn. 1). The authors concede only that the AA may be uncertain (p. 23).
- **The "race" is not a race.** Reports are simultaneous and order is a fair coin. There is no timing, pre-emption or investigation-driven urgency within a period, and the marker is instantaneous (p. 7).
- **Equilibrium selection by Pareto dominance among firms** (pp. 14–15) is assumed, not derived. Risk dominance or coordination failure is not discussed, even though $(N,N)$ and $(R,R)$ coexist when (2) holds.
- **Repeated or static?** The model is an infinitely repeated game with grim trigger (pp. 8, 11), yet fn. 27 calls it "a static framework". There is also no conviction-driven breakdown: along $(N,N)$ firms keep colluding after an investigation even if convicted (Table 1, p. 16).
- **Bertrand normalization:** $\pi_C=\underline\pi=0$, $\pi_D=2\pi_M$. The results claim generality only via the earlier SSRN version (fn. 18).
- **Independence of evidence** ($p_2$ formula) is a strong functional-form choice, defended only informally (fn. 10).
- **No damages, individual sanctions or debarment.** Only the administrative fine $F$ enters payoffs, and $F$ is exogenous.
- **No proofs for Proposition 2 or for Section 4's claims** ("Straightforward computations show…", p. 23; fn. 26).
- **Exposition slips:**
  - (i) $p_{RN,RN}$ is missing an $\alpha$ (p. 25; see §3.8).
  - (ii) The proof of Proposition 1 ends with "Consequently, $p_{N,R}>p_{R,R}$" (p. 33), where the argument (step 6) requires $p_{R,N}>p_{R,R}$.
  - (iii) p. 28 states "$p_{R,N}(\alpha)<p_{R,R}(\alpha)$" unconditionally, while p. 21 and step 6 (p. 32) show that the ranking flips at $p=\hat p$.
  - (iv) The title promises "optimal leniency programs", but the paper compares three features under all-or-nothing leniency. It does not optimise over the reduction schedule.

## 6. Course concepts used (Tadelis-style)

- **Static simultaneous-move game in normal form:** Table 1 is a 2×2 reduced normal form (p. 16).
- **Nash equilibrium of a subgame:** best-response conditions (1)–(3) (pp. 14–15). **Multiple equilibria and selection by Pareto dominance** (pp. 14–15).
- **Prisoner's-dilemma structure:** when $p>p_{N,N}(\alpha)$, $N$ is not a best response to $N$. If (1) holds, $(R,R)$ is the unique equilibrium even though $(N,N)$ gives both firms more (p. 15). When (2) holds, the subgame is a coordination game instead. This is my reading; the paper does not use the PD label.
- **Weak dominance and iterated elimination of weakly dominated strategies:** marker strategies (p. 24).
- **Infinitely repeated game:** grim-trigger strategies, discounting, cartel stability $\delta>1/2$, the one-shot deviation logic behind (2), (4), (5), (8) (pp. 11, 14–17).
- **Subgame perfection, informally:** separate investigation and no-investigation subgames, continuation values. The AA moves first and commits to $(\alpha,p)$, giving a Stackelberg/mechanism-like outer problem (constrained minimization, Lagrangian; pp. 18, 31–32).
- **Nature's moves:** the investigation lottery $\alpha$ and the fair tie lottery.
- **Expected payoffs.**
- **Not used:** Bayesian games or incomplete information (everything is complete information), and no perfect Bayesian equilibrium.

## 7. Implications for the student group's two-whistleblower model (CADE)

Group's assumptions: any report gives conviction with certainty; a 1/2 tie lottery if both report; leniency only for the first; a TCC discount $s$ for the second; double civil damages for non-signatories. **Brazilian legal details below come from the task brief and general knowledge, not from this paper. Verify them against Lei 12.529/2011 (arts. 85–86), RICADE and Lei 14.470/2022 before relying on them.**

**What they can legitimately borrow:**
1. **The tie rule.** A fair coin decides priority when both report, so each firm's expected sanction is the average of the "first" and "second" outcomes (p. 8). In Blatter et al. the second gets nothing, so the expected fine is $\tfrac12\cdot0+\tfrac12 P F$. With a TCC discount $s$ for the second and certain conviction, the analogue is $\tfrac12\cdot 0+\tfrac12(1-s)F=(1-s)F/2$ (if $s$ is the discount fraction). **"$pF/2$" holds only when the second pays the full fine and conviction has probability $p$.** With the TCC it must become $(1-s)F/2$ plus damages terms. If the group writes $pF/2$ with a TCC in place, it double-counts or ignores $s$.
2. **The best-response logic for the second reporter:** compare the expected fine from reporting (shared priority) with the fine from silence (pays in full when the other is first) (p. 14).
3. **The reduced 2×2 normal form** with continuation values in the $(N,N)$ cell (Table 1, p. 16), and Pareto-dominance selection, if they state it as an assumption (pp. 14–15).
4. **The decomposition into investigation and no-investigation subgames,** with deterrence achieved by making self-reporting before any investigation attractive (pp. 16–18). It maps well onto CADE leniency being available before or after an investigation starts.
5. **Footnote 11 (p. 10):** settlement differs from leniency because it requires a guilty plea. This is directly relevant for distinguishing the TCC from the leniency agreement.

**Where the models differ:**
- **Certain conviction removes the paper's core mechanism.** With certain conviction ($\rho_i=1$ or $p_i=p_2=1$), $p_2\le 2p_a$ always holds ($1\le 2$). The second report does not raise the conviction probability, so the high-evidence firm's reason to stay silent disappears ($\hat p$ in (1) is not even defined when $\rho_a=1$). Asymmetry and cumulativeness play no role, and minimum standards and markers become meaningless. The group's model is then a **perfect-evidence special case** (Motta–Polo / Harrington style), which Blatter et al. explicitly depart from (pp. 3, 5; fn. 2 p. 6). The group should cite B-E-S for the tie lottery only, not for the evidence structure.
- **The second reporter's payoff.** In B-E-S the second pays the full $F$ (US rule). In the CADE design the second gets the TCC discount, so reporting second is *more* attractive than in B-E-S, and $R$ is a strict best response to $R$ whenever silence costs more than $(1-s)F/2$. With double damages for non-signatories, silence against a reporter costs $F+2D$ versus a signatory's single $D$, which strengthens this further.
- **No civil damages in B-E-S.** Only the administrative fine enters (p. 8). The double-damages asymmetry is new to the group's model.
- **Dynamics.** B-E-S is an infinitely repeated game with grim trigger, an investigation lottery $\alpha$ and an AA choosing $(\alpha,p)$ at minimum cost (pp. 8–13). If the group's game is one-shot, the "$N$" payoff must include a detection probability without reports, which is the analogue of the AA's stand-alone $p$; otherwise $(N,N)$ is trivially dominant or dominated.
- **Equilibrium selection.** If in the group's game $(N,N)$ and $(R,R)$ are both equilibria, B-E-S would select $(N,N)$ by Pareto dominance (p. 15). If the group reports $(R,R)$ as "the" outcome, they depart from B-E-S's convention and must justify it (e.g. risk dominance, or a PD-type parameter region where $(N,N)$ is not an equilibrium).
- **Marker and race timing.** The CADE leniency queue resembles a marker (only the first gets leniency). B-E-S warn that with a marker the second in line withholds evidence (p. 24). The TCC discount for the second is exactly a device that keeps the second report coming, an angle the group can discuss. B-E-S do not model it (all-or-nothing, p. 5).
- **Ringleader exclusion and minimum-evidence standards:** absent from the group's setting.

## 8. Quotable sentences (verbatim)

1. "Firms have imperfect cumulative evidence of the collusion. That is, cartel conviction is not automatic if one firm reports. Reporting makes conviction only more likely: The more that firms report, the more likely is conviction." (Abstract, p. 1)
2. "If both firms choose to report, nature determines with equal probability who is first. Accordingly, in expectation each firm obtains half the leniency." (p. 8)
3. "if both firms report, each of them pays in expectation F/2." (p. 8)
4. "Firm b pays the fine for sure rather than with probability 1/2; in return it reduces the probability of conviction from p2 to pa." (p. 14)
5. "pR,N(α) > pR,R(α) means that it is more difficult for the AA to deter cartels with asymmetric firms than cartels with symmetric firms. This case distinguishes our analysis from previous work." (p. 21)
6. "Such a minimum standard provides the high-evidence firm with strong incentives to report: It can be sure to avoid the fine if it chooses to report; the low-evidence firm cannot interfere." (p. 23)
7. "With a marker, firms never reveal the entire evidence: The AA gets only one report: with equal probability the high- or the low-evidence report." (p. 30)
8. "Combining minimum-evidence standards with ringleader discrimination is not advisable because this may effectively result in no leniency at all." (p. 30)

Extra, for the TCC/leniency distinction: "By contrast, settlement is a tool to speed up the procedure to reach a decision. Both the US Department of Justice and the European Commission require that the parties plead guilty to settle a cartel case." (fn. 11, p. 10)
