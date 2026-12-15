---
tags: [theory, concept]
date: 2026-12-05
---

# Relational contracts, reputation and efficiency wages

Many agreements cannot be enforced by a court: whether a supplier "did the job right", whether a
worker "really tried", whether a trader "dealt honestly" can be seen by the parties but not proven
to a judge. Such agreements survive when breaking them costs the cheater a valuable future: the
relationship itself, a reputation in front of future partners, or a well-paid job. This note derives
the incentive condition in three settings: the trust game with a long-lived trustee and its reputation
version, the efficiency wage that makes a job worth keeping honestly, and the general relational
contract with a discretionary bonus; then bonds and guarantors that lend the missing future to
strangers, and tournaments that pay for rank. The first three are one inequality: the gain from cheating today is
at most the discounted value of what cheating destroys, weighted by the probability that cheating is
detected. Reach for it when a question mentions trust, honesty, a bonus "promised but not written",
reputation, shirking and dismissal, or a wage above the market rate.

**Prerequisites:** [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|C17 · grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|C17 · critical discount factor]] · [[Listas/theory/concepts/C17-infinitely-repeated#Probability of continuation|C17 · probability of continuation]] · [[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|C12 · backward induction]] · [[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|C16 · unraveling]] · [[Listas/theory/concepts/C18-collusion#The cartel as a repeated prisoners dilemma|C18 · the cutoff template]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05 · discount factor]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]].
**Lecture notes:** [[Notas/L06/L06-05-reputation-trust|L06 · reputation and trust]] · [[Notas/L06/L06-06-institutions-reputation|L06 · institutions and reputation]] · [[Notas/L06/L06-07-efficiency-wages|L06 · efficiency wages]] · [[Notas/L06/L06-08-relational-contracts|L06 · relational contracts]].
**Books:** Tadelis §10.5 Sequential Interaction and Reputation (p. 204): 10.5.1 Cooperation as Reputation (p. 204), 10.5.2 Third-Party Institutions as Reputation Mechanisms (p. 205), 10.5.3 Reputation Transfers without Third Parties (p. 207); Gibbons §2.3.D Efficiency Wages (p. 107); Milgrom & Roberts Ch. 8, Efficiency Wages for Employment Incentives (p. 250; the Shapiro–Stiglitz model p. 250, mathematical example p. 254) and Reputations as Contract Enforcers (p. 259; the trust game p. 259, limits of reputations p. 264, reputations aided by institutions p. 266); Tadelis Ch. 17 Building a Reputation (p. 339, background).

## Trust games and reputation

### Statement

**Stage game** (Milgrom & Roberts's box, p. 261). Player 1, the trustor, chooses Trust ($T$) or
Not ($N$). After $T$, player 2, the trustee, chooses Honor ($H$) or Abuse ($A$). Payoffs
(trustor, trustee), with $V,G,L>0$:

| | Honor | Abuse |
|---|---|---|
| **Trust** | $V,\ V$ | $-L,\ V+G$ |
| **Not** | $0,\ 0$ | $0,\ 0$ |

$V$ is the value of honored trust to each side, $G$ the trustee's extra gain from abusing it, $L$
the trustor's loss when abused.

1. **One shot:** the unique subgame-perfect outcome is Not, with payoffs $(0,0)$, Pareto-dominated by
   $(V,V)$.
2. **Infinitely repeated with discount factor $\delta$**, grim trigger: the trustor trusts as long as
   trust has never been abused, and never trusts after an abuse; the trustee honors as long as it has
   never abused, and abuses whenever trusted after an abuse. This is a subgame-perfect equilibrium iff
   $$\frac{V}{1-\delta}\ \ge\ V+G\quad\Longleftrightarrow\quad\delta\ \ge\ \frac{G}{V+G}.$$
3. **Reputation with a sequence of partners.** The same condition holds when the trustee is
   long-lived and faces a **new** trustor each period, provided each trustor observes the trustee's
   past and trusts iff it has never abused. The trustor's incentive is myopic (trust iff he expects
   honor); all the discipline falls on the long-lived player.
4. **Imperfect transmission.** If an abuse becomes known to future trustors only with probability
   $\rho$, the trustee honors iff
   $$G\ \le\ \rho\,\frac{\delta}{1-\delta}\,V .$$
5. **Finite horizon.** If the relationship has a known last period, trust unravels by backward
   induction ([[Listas/theory/concepts/C16-finitely-repeated#Reputation and finite horizons|C16]]).

### Intuition

The trustee's honesty is an asset whose dividend is the future trust it buys. Abusing trust once
pays $G$ extra today but sells the asset for nothing. A reputation is the same asset held in front
of many people who talk to each other: it is valuable only if news of an abuse travels, and only
if there is a long enough future in which to collect on it.

### Derivation

**One shot.**

1. Backward induction ([[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|C12]]):
   at the trustee's node, $V+G>V$ because $G>0$, so the trustee abuses.
2. The trustor anticipates abuse and compares $-L$ (trust) with $0$ (not); $0>-L$, so he does not
   trust.

**Repeated: the trustee on the path.**

3. Honor forever: $V$ every period, worth $V(1+\delta+\delta^2+\cdots)=\frac{V}{1-\delta}$
   ([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05]]).
4. Best one-shot deviation: abuse today, $V+G$; then never trusted, $0$ every later period.
5. Honor iff $\frac{V}{1-\delta}\ge V+G$. Multiply by $1-\delta>0$ (direction kept):
   $V\ge(V+G)(1-\delta)$.
6. Expand: $V\ge V+G-\delta(V+G)$. Subtract $V$ and add $\delta(V+G)$ to both sides:
   $\delta(V+G)\ge G$.
7. Divide by $V+G>0$: $\delta\ge\frac{G}{V+G}$. In the template of
   [[Listas/theory/concepts/C18-collusion#The cartel as a repeated prisoners dilemma|C18]]:
   $\pi^c=V$, $\pi^d=V+G$, $\pi^N=0$, and $\frac{(V+G)-V}{(V+G)-0}=\frac{G}{V+G}$.

**Repeated: the trustor and the off-path histories.**

8. On the path the trustor gets $V>0$ every period by trusting, against $0$ by not trusting: trust is a
   best response to a trustee who honors.
9. After an abuse, the trustee's strategy prescribes abuse whenever trusted, so not trusting ($0>-L$)
   is a best response; and since the trustor never trusts again whatever the trustee does, the
   trustee gains nothing by honoring an off-path trust and abusing ($V+G>V$) is its best response.
   Both prescriptions are best responses after every history, as subgame perfection requires
   ([[Listas/theory/concepts/C17-infinitely-repeated#Histories and strategies|C17 · histories]]).

**Sequence of short-lived trustors.**

10. Each trustor lives one period, so his payoff is the stage payoff: trust iff he expects honor
    ($V>0$), not trust if he expects abuse ($0>-L$). Under the strategy "trust iff the trustee has
    never abused", each trustor is best-responding to the trustee's strategy.
11. The trustee faces exactly the same streams as in steps 3–4 (trusted forever, or abused once and
    never trusted again), so its condition is unchanged: $\delta\ge\frac{G}{V+G}$.

**Imperfect transmission.**

12. Let $W$ be the trustee's value with a clean record, honoring forever: $W=V+\delta W$, so
    $W=\frac{V}{1-\delta}$ (solve the linear equation,
    [[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
13. One-shot deviation: abuse today ($V+G$); with probability $\rho$ the news spreads and the trustee
    gets $0$ forever; with probability $1-\rho$ the record still looks clean and it continues with
    value $W$. Expected value: $V+G+\delta\big[\rho\cdot0+(1-\rho)W\big]$
    ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
14. Honor iff $V+\delta W\ge V+G+\delta(1-\rho)W$. Subtract $V+\delta(1-\rho)W$ from both sides:
    $\delta\rho W\ge G$, i.e. $G\le\rho\frac{\delta}{1-\delta}V$. With $\rho=1$ this is step 7
    rearranged ($G\le\frac{\delta}{1-\delta}V\iff G(1-\delta)\le\delta V\iff G\le\delta(V+G)$).

**$\delta$ as frequency or continuation.** If meetings occur every $t$ years at interest rate $r$,
$\delta=(1+r)^{-t}$; if after each meeting another occurs with probability $\beta$, the expected
value of the future multiplies by $\beta$ and $\delta$ is replaced by the product of time discount and
$\beta$ ([[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05]],
[[Listas/theory/concepts/C17-infinitely-repeated#Probability of continuation|C17]]).

### Generic illustration

$V=3$, $G=2$, $L=4$.

- Cutoff $\delta^*=\frac{2}{3+2}=0.4$. At $\delta=0.5$: honor $3/0.5=6$, abuse $3+2=5$. Honor.
- Meetings every $t$ years at $r=6\%$: $\delta=(1.06)^{-t}\ge0.4$ iff $t\ln1.06\le\ln2.5$ iff
  $t\le\frac{0.9163}{0.0583}=15.7$ years (take logs of both sides, [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08]];
  $\ln$ is increasing, and dividing by $\ln1.06>0$ keeps the direction).
- With imperfect transmission $\rho=0.5$ and $\delta=0.5$: $\rho\frac{\delta}{1-\delta}V=0.5\cdot1\cdot3=1.5<2=G$,
  so the trustee abuses; it needs $\frac{\delta}{1-\delta}\ge\frac{G}{\rho V}=\frac43$, i.e.
  $\delta\ge\frac47\approx0.571$.

### Recognize it when

- One party moves first and exposes itself (lends, ships, pays in advance, delegates), and the other
  then decides whether to honor that.
- "Reputation", "brand name", "word of mouth", "traders who share information", "guild", "credit bureau".
- The question asks whether trust can be sustained, how often parties must meet, or what happens with
  a known last interaction.

### Common mistakes

- Giving the trustee only $G$ (not $V+G$) in the period of abuse.
- Writing strategies that say what to do only on the path. A subgame-perfect strategy prescribes play
  after **every** history, including histories where the player itself deviated.
- Imposing a repeated-game condition on short-lived trustors: they best-respond period by period.
- Forgetting that a known end date destroys the equilibrium in a finitely repeated game with a unique
  stage equilibrium.
- Treating the transmission probability as a discount on $G$ rather than on the future loss.

## Efficiency wages and the no-shirking condition

### Statement

(Shapiro–Stiglitz style, as in Gibbons §2.3.D and Milgrom & Roberts p. 250.) A worker employed at
wage $w$ per period chooses each period to **work** (disutility $e>0$) or **shirk** (no disutility).
Effort is not observed directly; shirking is **detected** with probability $d\in(0,1]$ in the period
it happens, and a detected shirker is fired and earns the outside option $w_0$ per period forever,
worth $U=\frac{w_0}{1-\delta}$. A worker who is never caught keeps the job. The **no-shirking
condition** (NSC) is
$$w\ \ge\ w_0+e+\frac{1-\delta}{\delta\,d}\,e .$$
The last term is the **efficiency-wage premium**: a rent above the worker's opportunity cost
$w_0+e$. In Gibbons's notation the probability that shirking goes undetected is $p=1-d$, and the NSC
reads $w^*\ge w_0+e+\frac{(1-\delta)e}{\delta(1-p)}$ ((2.3.5), p. 110). The firm also needs
$y-w\ge0$ (output per period covers the wage), so a working relationship exists iff
$$y-e-w_0\ \ge\ \frac{1-\delta}{\delta d}\,e\quad\Longleftrightarrow\quad\delta\ \ge\ \frac{e}{e+d\,(y-e-w_0)}.$$

Milgrom & Roberts write the same comparison with a per-year gain $g$ from cheating, detection
probability $p$ and a multiplier $N$ for the value of future years: cheating pays iff
$g>p(w-\bar w)N$ ((8.1), p. 251).

### Intuition

Dismissal is a punishment only if the job is better than the alternative. Paying exactly the market
wage makes the worker indifferent to being fired, so the threat is empty. The firm therefore pays a
rent, and the rent must be larger when detection is rare (shirking is caught less often) and when
the worker is impatient (the future rent weighs less). Wage and monitoring substitute for each other.

### Derivation

**By the one-shot deviation principle.**

1. Value of working forever: $V_E=(w-e)+\delta V_E$, so $(1-\delta)V_E=w-e$ and
   $V_E=\frac{w-e}{1-\delta}$ (collect $V_E$ on the left, divide by $1-\delta>0$).
2. Shirk once, then return to working if not fired: today $w$ (no effort cost); tomorrow, with
   probability $d$ the worker is fired (value $U$), with probability $1-d$ he keeps the job (value
   $V_E$). Expected value: $w+\delta\big[dU+(1-d)V_E\big]$ (linearity of expectation,
   [[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
3. NSC: $w-e+\delta V_E\ \ge\ w+\delta dU+\delta(1-d)V_E$.
4. Cancel $w$ and subtract $\delta(1-d)V_E$ from both sides: $-e+\delta dV_E\ge\delta dU$, i.e.
   $\delta d\,(V_E-U)\ge e$.
5. Divide by $\delta d>0$: $V_E-U\ge\frac{e}{\delta d}$. The rent from keeping the job must exceed
   the cost of effort, scaled up by $\frac{1}{\delta d}$.
6. Substitute $V_E-U=\frac{w-e}{1-\delta}-\frac{w_0}{1-\delta}=\frac{w-e-w_0}{1-\delta}$ and multiply by
   $1-\delta>0$: $w-e-w_0\ge\frac{(1-\delta)e}{\delta d}$, which is the NSC.

**By comparing "shirk forever" with "work forever" (Gibbons's route).**

7. Shirking forever: $V_S=w+\delta\big[(1-d)V_S+dU\big]$. Collect $V_S$:
   $V_S\big(1-\delta(1-d)\big)=w+\delta dU$, so
   $V_S=\frac{w+\delta d\,w_0/(1-\delta)}{1-\delta(1-d)}=\frac{(1-\delta)w+\delta d\,w_0}{(1-\delta)(1-\delta+\delta d)}$
   (multiply numerator and denominator by $1-\delta$).
8. $V_E\ge V_S$: multiply both sides by $(1-\delta)(1-\delta+\delta d)>0$:
   $(w-e)(1-\delta+\delta d)\ge(1-\delta)w+\delta d\,w_0$.
9. Expand the left side: $(1-\delta)w+\delta dw-e(1-\delta+\delta d)$. Cancel $(1-\delta)w$ on both
   sides: $\delta dw-e(1-\delta)-e\delta d\ge\delta dw_0$.
10. Divide by $\delta d>0$: $w-\frac{(1-\delta)e}{\delta d}-e\ge w_0$, the same NSC. The two routes
    agree, as the one-shot deviation principle guarantees.

**The firm's side and the patience required.**

11. The firm pays $w$ forever and gets $y$ (effort makes output high for sure) as long as the worker
    works; offering less than the NSC wage leads to shirking. So it employs at the lowest NSC wage iff
    $y-w\ge0$. Substitute the lowest NSC wage: $y-w_0-e\ge\frac{(1-\delta)e}{\delta d}$.
12. Write $S=y-e-w_0>0$ (the surplus of the relationship). Multiply by $\delta d>0$:
    $\delta dS\ge e-\delta e$, so $\delta(dS+e)\ge e$ and $\delta\ge\frac{e}{e+dS}$.

**Comparative statics of the premium** $\frac{(1-\delta)e}{\delta d}$: it falls as $d$ rises (better
monitoring), falls as $\delta$ rises (a longer or more valued future), rises with $e$. As $d\to0$ it
explodes. In the Shapiro–Stiglitz labour-market version $w_0$ is the value of being unemployed and
looking for work: low unemployment raises it, which raises the NSC wage ("unemployment as a worker
discipline device").

### Generic illustration

$w_0=20$, $e=4$, $\delta=0.8$, $d=0.5$.

- Premium $\frac{0.2\cdot4}{0.8\cdot0.5}=\frac{0.8}{0.4}=2$, so $w\ge20+4+2=26$.
- Check at $w=26$: $V_E=\frac{26-4}{0.2}=110$, $U=\frac{20}{0.2}=100$. Shirk once:
  $26+0.8\,[0.5\cdot100+0.5\cdot110]=26+84=110=V_E$. The worker is exactly indifferent, as the
  binding NSC says.
- Doubling detection to $d=1$ halves the premium to 1: $w\ge25$.
- If output is $y=27$: $S=27-4-20=3$ and $\delta\ge\frac{4}{4+0.5\cdot3}=0.727$; at $\delta=0.8$ the firm
  earns $27-26=1\ge0$ per period.

### Recognize it when

- A worker, official or agent can "cheat", "shirk", "take bribes", and the only sanction is dismissal.
- "Wage above the market rate", "deferred compensation", "pension lost if fired", "monitoring
  probability".
- The question asks for the wage that deters cheating, or how that wage moves with detection,
  patience or the expected length of employment.

### Common mistakes

- Confusing the probability of **detection** ($d$, Milgrom & Roberts's $p$) with the probability that
  shirking **goes undetected** (Gibbons's $p$).
- Forgetting the outside option: the worker loses $V_E-U$, not $V_E$, when fired.
- Charging the effort cost in the shirking stream, or omitting it from the working stream.
- Taking the NSC as the whole problem: the firm must also find the relationship profitable
  ($y\ge w$).
- Treating the premium as waste. It is the price of incentives when output-contingent pay cannot be
  enforced.

## Relational contracts

### Statement

A principal and an agent interact repeatedly with common discount factor $\delta$. Each period the
principal pays an enforceable salary $s$; the agent chooses effort (cost $k>0$), which yields output
$y$ (no effort yields $0$). Output is **observable but not verifiable**, so a promised bonus $b$ paid
"if output is high" cannot be enforced by a court. Outside options per period: agent $\bar u$,
principal $0$. Let $S=y-k-\bar u>0$ be the per-period surplus of the relationship. Strategies: the
principal pays $s$ and, if output is high, the bonus $b$; the agent works; any deviation (no effort,
or a bonus not paid) ends the relationship forever.

**Result** (relational contracts with a discretionary bonus). An agreement inducing effort exists iff
$$k\ \le\ \frac{\delta}{1-\delta}\,S\quad\Longleftrightarrow\quad\delta\ \ge\ \frac{k}{k+S}.$$
Only the **total** surplus matters: the salary $s$ moves rents between the parties without affecting
feasibility. Bonuses in $\big[k-\frac{\delta}{1-\delta}R_A,\ \frac{\delta}{1-\delta}R_P\big]$ work,
where $R_A$ and $R_P$ are the agent's and the principal's per-period rents.

**The unifying inequality** (all of this note and [[Listas/theory/concepts/C18-collusion|C18]]):
cooperation is self-enforcing iff
$$\underbrace{v^d-v^c}_{\text{gain from reneging today}}\ \le\ \frac{\delta}{1-\delta}\cdot\underbrace{\rho}_{\text{detection}}\cdot\underbrace{(v^c-v^p)}_{\text{stake per period}}.$$

### Intuition

Each side is tempted at a different moment: the agent before working (save the effort cost), the
principal after output is in (keep the bonus). Each side's honesty is secured by its own share of
the future surplus. Since the salary can shift surplus from one side to the other, what limits the
agreement is whether the whole future surplus, discounted, covers the whole temptation. An
efficiency wage is the special case with no bonus, where all the incentive sits in the agent's rent.

### Derivation

1. **Per-period payoffs on the path.** Agent: $s+b-k$. Principal: $y-s-b$. Define the rents over the
   outside options: $R_A=s+b-k-\bar u$ and $R_P=y-s-b$. Adding: $R_A+R_P=y-k-\bar u=S$ ($s$ and $b$
   cancel).
2. **Values.** Staying forever on the path is worth $\frac{s+b-k}{1-\delta}$ to the agent and
   $\frac{y-s-b}{1-\delta}$ to the principal; breakdown is worth $\frac{\bar u}{1-\delta}$ and $0$.
3. **Agent's constraint.** Working: $s+b-k$ today plus $\delta\frac{s+b-k}{1-\delta}$. Shirking: output
   is $0$, no bonus, relationship ends: $s$ today plus $\delta\frac{\bar u}{1-\delta}$. Work iff
   $b-k+\frac{\delta}{1-\delta}(s+b-k-\bar u)\ge0$ (subtract $s$ and collect the future terms), i.e.
   $$b\ \ge\ k-\frac{\delta}{1-\delta}R_A .$$
4. **Principal's constraint** (after high output). Pay: $-b$ now plus $\delta\frac{y-s-b}{1-\delta}$.
   Renege: $0$ now and $0$ afterwards. Pay iff
   $$b\ \le\ \frac{\delta}{1-\delta}R_P .$$
5. **A bonus exists** iff the lower bound in step 3 is below the upper bound in step 4:
   $k-\frac{\delta}{1-\delta}R_A\le\frac{\delta}{1-\delta}R_P$. Move $R_A$ to the right:
   $k\le\frac{\delta}{1-\delta}(R_A+R_P)=\frac{\delta}{1-\delta}S$ (step 1).
6. **Solve for $\delta$.** Multiply by $1-\delta>0$: $k(1-\delta)\le\delta S$, so $k\le\delta(k+S)$ and
   $\delta\ge\frac{k}{k+S}$ ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04]]).
7. **The split is free.** Given any $R_A\ge0$, $R_P\ge0$ with $R_A+R_P=S$, choose $b$ in the interval
   of step 5 and then $s$ from $R_P=y-s-b$. Participation holds because both rents are non-negative.
8. **Efficiency wages as a special case.** Set $b=0$ (no bonus): step 4 holds trivially and step 3
   becomes $k\le\frac{\delta}{1-\delta}R_A$, i.e. the agent's rent per period is at least
   $\frac{(1-\delta)k}{\delta}$: the NSC of the previous section with perfect detection $d=1$ and
   $s=w$, $k=e$, $\bar u=w_0$.
9. **Detection.** If a breach is observed with probability $\rho$ only, the expected future loss
   multiplies by $\rho$ (as in the trust game, step 14 of the first section), which gives the
   unifying inequality.

### Generic illustration

$y=10$, $k=3$, $\bar u=4$, so $S=3$ and $\delta^*=\frac{3}{3+3}=\frac12$.

- At $\delta=0.6$: $\frac{\delta}{1-\delta}=1.5$, so the future surplus is worth $1.5\cdot3=4.5\ge3=k$.
- Give the agent zero rent ($R_A=0$, $R_P=3$): the bonus must lie in $[3,\ 4.5]$. Take $b=4$; then
  $s+b-k=\bar u$ gives $s=3$.
- Agent: work, $3+4-3=4$ per period, value $4/0.4=10$; shirk, $3+0.6\cdot\frac{4}{0.4}=3+6=9$. Works.
- Principal: per period $10-3-4=3$, value $3/0.4=7.5$; paying costs 4 today and keeps
  $\delta\cdot7.5=4.5$; reneging saves 4 and loses 4.5. Pays.
- At $\delta=0.4$: $\frac{\delta}{1-\delta}S=\frac23\cdot3=2<3$: no bonus works, whatever the salary.

### Recognize it when

- "Implicit contract", "handshake agreement", "promised bonus", "subjective performance evaluation",
  "the court cannot verify quality".
- Both sides can renege at different moments of the period.
- The question asks which features of a relationship (frequency, surplus, transparency, end dates)
  make an informal agreement sustainable.

### Common mistakes

- Checking only the agent's incentive: the principal's promise to pay must be credible too.
- Believing a larger salary helps the agent's incentive by itself: it moves rents, not total surplus.
- Using verifiable contracts as the benchmark: if output were verifiable, a court-enforced bonus would
  need no repeated game.
- Forgetting that a relationship known to end at a fixed date unravels from the end, like any
  finitely repeated game with a unique stage equilibrium.

## Bonds and third-party enforcement

### Statement

When the parties themselves meet too rarely for reputation to work, a **third party** can supply the
missing future.

1. **Bond.** Before the trust game, the trustee deposits a bond $B$ with a holder; the bond is returned
   if trust is honored and forfeited if it is abused. Even in a single meeting the trustee honors iff
   $$B\ \ge\ G .$$
2. **Guarantor.** The bond holder is itself tempted to keep the bond. A guarantor who earns a fee $w$ per
   period from its business, and loses that business forever if it ever keeps a bond, is honest iff
   $$\frac{w}{1-\delta}\ \ge\ B .$$
   (Tadelis §10.5.2, p. 205; this is the comparison of p. 207.) A bond scheme works iff
   $G\le B\le\frac{w}{1-\delta}$, which requires $w\ge(1-\delta)G$: the guarantor's fee must at least
   pay the "interest" on the temptation.
3. **Reputation intermediaries** (the law merchant, credit bureaus, rating agencies; Milgrom & Roberts
   p. 266, Tadelis §10.5.3, p. 207). Traders who meet once are disciplined by future trades with
   **other** traders if an intermediary records and transmits cheating. In the condition of the first
   section, $G\le\rho\frac{\delta}{1-\delta}V$, the intermediary raises the transmission probability
   $\rho$; the intermediary's own honesty must in turn be supported by its long-lived stream of fees.

### Intuition

A bond converts a future punishment into a present one, so it works without repetition, but it only
moves the trust problem to whoever holds the money. That holder is a long-lived player with many
clients, so its own reputation, worth a stream of fees, is what makes the bond safe. Institutions do
not abolish the repeated-game logic; they concentrate it in a party patient and well-paid enough to
pass it.

### Derivation

1. **Trustee with a bond, one meeting.** Honor: $V$, bond returned. Abuse: $V+G$ minus the forfeited
   bond, $V+G-B$. Honor iff $V\ge V+G-B\iff B\ge G$ (subtract $V$, add $B$).
2. **Trustor.** If the trustee honors, trusting gives $V>0$; so the trustor trusts.
3. **Guarantor.** Each period the guarantor holds a bond and either returns it (and keeps earning $w$
   every period, worth $w(1+\delta+\delta^2+\cdots)=\frac{w}{1-\delta}$,
   [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05]]) or keeps it (gains $B$ once,
   and no trader ever deals with it again: 0 afterwards, and no fee this period because the trade
   collapses). Honest iff $\frac{w}{1-\delta}\ge B$.
4. **Both together.** A bond $B$ that deters the trustee and is safe with the guarantor exists iff the
   interval $[G,\frac{w}{1-\delta}]$ is non-empty: $G\le\frac{w}{1-\delta}\iff w\ge(1-\delta)G$
   (multiply by $1-\delta>0$).
5. **In terms of patience.** $\frac{w}{1-\delta}\ge G\iff1-\delta\le\frac wG\iff\delta\ge1-\frac wG$:
   the smaller the fee relative to the temptation, the more patient the guarantor must be.
6. **Intermediary.** Without it, a trader cheated in a one-time meeting cannot warn the next partner:
   $\rho=0$ and the condition $G\le\rho\frac{\delta}{1-\delta}V$ fails. If the intermediary passes the
   record to every future partner ($\rho=1$), the condition becomes the two-party one,
   $\delta\ge\frac{G}{V+G}$ (first section, steps 12–14). The intermediary is paid to keep accurate
   records, and its honesty is again a guarantor-type condition: its fee stream must exceed what it
   could gain by falsifying a record.

### Generic illustration

Temptation $G=3$; the guarantor collects $w=0.4$ per period.

- At $\delta=0.9$: $\frac{0.4}{0.1}=4$, so any bond $B\in[3,4]$ works; the trustee honors even in a
  single meeting.
- At $\delta=0.85$: $\frac{0.4}{0.15}=2.67<3$: no bond both deters the trustee and is safe with the
  guarantor. The minimum patience is $1-\frac{0.4}{3}=0.867$.
- Doubling the fee to $0.8$ lowers the requirement to $\delta\ge1-\frac{0.8}{3}=0.733$.

### Recognize it when

- "Deposit", "escrow", "bond", "guarantee", "insurance against default", "a trusted third party".
- "Law merchant", "private judges", "merchant guilds", "credit bureau", "rating agency".
- A question asks why an institution makes trade possible among strangers, or what it must earn to be
  trustworthy.

### Common mistakes

- Stopping at $B\ge G$ and forgetting that the bond holder can steal the bond.
- Requiring the bond to cover $V+G$ rather than the gain $G$ (the trustee keeps $V$ by honoring).
- Treating the guarantor's fee as a pure transfer: it is the rent that makes the guarantor honest, the
  same role as the efficiency-wage premium.

## Tournaments and relative performance pay

### Statement

(Lazear–Rosen; Gibbons §2.2.D Tournaments, p. 79.) Two risk-neutral workers produce
$y_i=e_i+\varepsilon_i$, where $e_i$ is effort with cost $c(e_i)$ ($c'>0$, $c''>0$) and the noise terms
$\varepsilon_1,\varepsilon_2$ are i.i.d. with density $f$. The firm pays a **prize** $W_H$ to the worker
with the higher output and $W_L<W_H$ to the other. Let $D=\varepsilon_j-\varepsilon_i$, with CDF $H$
and density $h$, symmetric about 0. Then:

- worker $i$ wins with probability $H(e_i-e_j)$;
- in a symmetric equilibrium effort $e^*$ solves
  $$(W_H-W_L)\,h(0)=c'(e^*);$$
- participation requires $\frac{W_H+W_L}{2}-c(e^*)\ge\bar u$;
- to induce the efficient effort ($c'(e)=1$ when a unit of output is worth 1) the firm sets the
  **prize spread** $W_H-W_L=\frac{1}{h(0)}$ and uses the level $\frac{W_H+W_L}{2}$ to meet participation.

**Relative performance** filters common noise: if $y_i=e_i+\eta+\varepsilon_i$ with a shock $\eta$
common to both workers, $\eta$ cancels in the comparison and does not affect the winning probability.

### Intuition

A tournament pays for rank, not for the level of output. Working harder raises the probability of
winning, at a rate given by how likely the race is to be close ($h(0)$): with very noisy output an
extra unit of effort rarely changes the ranking, so the spread must be large. Because only the
difference between the two outputs matters, anything that hits both workers alike (a recession, a bad
batch of inputs) drops out.

### Derivation

1. **Winning probability.** $i$ wins iff $e_i+\varepsilon_i>e_j+\varepsilon_j\iff\varepsilon_j-\varepsilon_i<e_i-e_j$,
   so $\Pr(i\text{ wins})=H(e_i-e_j)$ (ties have probability zero with continuous noise).
2. **Density of the difference.** Condition on $\varepsilon_i=u$:
   $H(x)=\Pr(\varepsilon_j-\varepsilon_i\le x)=\int f(u)\,F(u+x)\,du$ (independence,
   [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07]]).
   Differentiate under the integral
   ([[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07]]):
   $h(x)=\int f(u)f(u+x)\,du$. Symmetry: replacing $x$ by $-x$ and substituting $u'=u-x$ gives the same
   integral, so $h(-x)=h(x)$ and $H(0)=\frac12$.
3. **Worker's problem.** Expected pay $W_L+(W_H-W_L)H(e_i-e_j)$, so the payoff is
   $W_L+(W_H-W_L)H(e_i-e_j)-c(e_i)$.
4. **FOC** in $e_i$, holding $e_j$ fixed (chain rule,
   [[Listas/theory/math/M01-derivatives#Chain rule|M01]];
   [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]]):
   $(W_H-W_L)\,h(e_i-e_j)=c'(e_i)$.
5. **Symmetric equilibrium** $e_i=e_j=e^*$: $(W_H-W_L)h(0)=c'(e^*)$. Effort rises with the spread, not
   with the level of the prizes.
6. **Participation.** In the symmetric equilibrium each wins with probability $H(0)=\frac12$, so
   expected pay is $\frac{W_H+W_L}{2}$; the worker joins iff $\frac{W_H+W_L}{2}-c(e^*)\ge\bar u$.
7. **The firm's design.** Expected output per worker is $e^*$ (the noise has mean zero) and expected
   pay $\frac{W_H+W_L}2$. With participation binding, the firm's profit per worker is
   $e^*-c(e^*)-\bar u$, maximized at $c'(e^*)=1$; step 5 then gives the spread $\frac{1}{h(0)}$.
8. **Uniform noise.** If $\varepsilon_i\sim U[-a,a]$, $f=\frac{1}{2a}$ on an interval of length $2a$, so
   $h(0)=\int f(u)^2du=\big(\frac1{2a}\big)^2\cdot2a=\frac{1}{2a}$, and the spread is $2a$: twice the
   noise range. For $|x|\le2a$, $h(x)=\frac{2a-|x|}{4a^2}$ (the overlap of two intervals of length $2a$
   shifted by $x$, times $\frac{1}{4a^2}$), and for $x\le0$, $H(x)=\frac{(2a+x)^2}{8a^2}$.
9. **Common shock.** With $y_i=e_i+\eta+\varepsilon_i$: $y_i>y_j\iff e_i+\varepsilon_i>e_j+\varepsilon_j$
   ($\eta$ subtracts out), so steps 1–7 are unchanged whatever the distribution of $\eta$.
10. **Second-order check.** The FOC describes a best response only if the payoff is concave near
    $e^*$, i.e. $(W_H-W_L)h'(x)<c''(e_i)$ around $x=0$; with too little noise the payoff can be flat or
    convex and the symmetric equilibrium fails. Check it in each application.

### Generic illustration

Output is worth 4 per unit, so efficiency requires $c'(e)=4$; $c(e)=\frac{e^2}{2}$ gives $e^*=4$, cost 8.
Noise uniform on $[-3,3]$ ($a=3$); outside option $\bar u=6$.

- $h(0)=\frac16$; the FOC $(W_H-W_L)\frac16=4$ gives a spread of 24.
- Participation: $\frac{W_H+W_L}2=6+8=14$, so $W_H=26$, $W_L=2$.
- Global check against $e_j=4$: for $e_i<4$, $h(e_i-4)=\frac{6-(4-e_i)}{36}$ and the marginal payoff is
  $24\cdot\frac{2+e_i}{36}-e_i=\frac{4-e_i}{3}>0$; for $4<e_i\le10$, it is $24\cdot\frac{10-e_i}{36}-e_i=\frac{20-5e_i}{3}<0$.
  So $e_i=4$ is the best response.
- Firm: expected output value $4\cdot4=16$ per worker, expected pay 14, profit 2.
- A common shock (a demand slump that cuts both outputs by the same amount) changes neither the
  winning probability nor the effort.

### Recognize it when

- "Promotion to the winner", "bonus to the best salesperson", "prizes", "rank-order", "relative
  performance evaluation".
- Output is noisy and the firm can rank workers more easily than it can measure levels.
- A common shock affects all workers.

### Common mistakes

- Thinking the prize **level** drives effort: the spread does; the level only secures participation.
- Using $f(0)$ instead of $h(0)$, the density of the **difference** of the two noise terms.
- Forgetting the second-order and participation checks.
- Ignoring the dark side in applications: a large spread also rewards sabotage and collusion between
  contestants (Milgrom & Roberts discuss influence activities, p. 269; not developed here).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Trust games and reputation

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 11|Question 11]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#6. Milgrom & Roberts Food for Thought 3|6. Milgrom & Roberts Food for Thought 3]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]]

### Efficiency wages and the no-shirking condition

- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#6. Milgrom & Roberts Food for Thought 3|6. Milgrom & Roberts Food for Thought 3]] · [[Listas/theory/maps/pratica-lecture-06#7. Milgrom & Roberts Food for Thought 4|7. Milgrom & Roberts Food for Thought 4]] · [[Listas/theory/maps/pratica-lecture-06#17. Milgrom & Roberts Mathematical Exercise 3|17. Milgrom & Roberts Mathematical Exercise 3]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]

### Relational contracts

- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]

### Bonds and third-party enforcement

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 11|Question 11]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]]

### Tournaments and relative performance pay

- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
<!-- used-in:end -->
