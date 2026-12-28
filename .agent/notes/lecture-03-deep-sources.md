# Lecture 3 deep narration: sources, numbers, errata (2026-12-25)

Files: `Leituras/lecture-03-deep/lecture-03-deep-00…15-*.txt` (16 parts) and the joined
`Leituras/lecture-03-deep-narrated.txt`. After editing a part, rebuild the joined file by joining the
parts in order with one blank line between them.

## Slide numbers

The narration speaks the numbers **printed** on `Aula/Lecture03.pdf` (1–49), not PDF pages (1–90,
overlays). Printed ← last PDF page: 4←7, 6←14, 10←23, 16←34, 19←40, 24←51, 30←63, 33←66, 36←70, 37←71,
38←72, 41←77, 45←81, 47←84, 48←87, 49←90. Slides 3, 7, 18, 39, 44 are section titles.

## Where things are in the books (read this session)

- Trees and strategies: Tadelis Ch. 7, pp. 129–150 (PDF = printed + 19). Credibility: §8.1–8.3, pp. 151–169.
- Capacity limits: Cabral §8.1, pp. 190–193 (residual demand and its rationing caveat, margin note p. 192);
  MWG §12.C, pp. 394–395 (Edgeworth 1897; Kreps and Scheinkman 1983); Gibbons p. 48. Tadelis has nothing.
- Existence of an SPE in finite games: Gibbons p. 124. Generalised backward induction: MWG p. 277.
- Conventions that differ: Gibbons does not count the whole game as a subgame (p. 123); MWG Def. 7.C.1
  (p. 226) ignores moves of Nature in "perfect information", Tadelis Def. 7.3 (p. 136) and slide 24 do not.

## Numbers computed for the narration (not printed in deck or books)

- **Slide 4 market** (demand 100 − p, c = 5, capacity 60, efficient rationing). Best response: 22.5 for
  rival prices up to 5 + 306.25/60 ≈ 10.104; empty from there to 52.5; 52.5 above. No pure equilibrium on the
  whole-cent grid either. With capacity k each: market-clearing price 100 − 2k is an equilibrium iff k ≤ 95/3
  (the Cournot output); price at cost iff k ≥ 95; none in between. Mixed equilibrium: support 10.10 to 22.5,
  F(p) = [60 − 306.25/(p − 5)]/(20 + p), profit 306.25, mean price 12.68, expected surplus 4,469.6 of 4,512.5.
- **Appendix model**, q̄ = 2/3: F(p) = 2 − 1/p on [1/2, 1], profit 1/3, median 2/3, mean ln 2 ≈ 0.693;
  q̄ = 0.6: mean 0.811; q̄ = 0.9: mean 0.125·ln 9 ≈ 0.2747.
- **Example 2**, all Nash: (O; o after O, anything after F) and (F; f after F, Pr(o after O) ≤ 1/2). SPE (O, of).
- **Example 3**, all Nash: (YO, o) and (N, Pr(o) ≤ 3/4). SPE: (YO, o), (NF, f), (N with O 2/3; o with 1/3).
- **Stackelberg vs Cournot**: consumer surplus 2,278.125 vs 1,800; total 3,796.875 vs 3,600; first best 4,050;
  leader at 33.75 on the reaction line earns 949.2; (28, 17) gives both firms more than the SPE.
- **Missile crisis**: six pure Nash; the war stage has no mixed equilibrium; with mutual retreat at −15
  both SPE give escalate, back down.
- **Bridge to Lecture 5**: grim trigger 9/17 (Gibbons p. 103); T periods of Cournot need δ ≥ 0.673 (T = 2),
  0.584 (3), 0.530 (10), never for T = 1; one period at 37.5 each works from 9/32.
- **Mini case with commitment**: announce 0.2, firm earns 9.8 (8 in the simultaneous game, 9 always monitoring).

## Errata and imprecisions

| Place | Issue |
|---|---|
| Slide 4 | Last branch of the profit is negative for $p_1 > 40$: read the quantity as $\max(40-p_1, 0)$. |
| Slide 6 | The four cases leave out equal prices below cost and equal prices at or above 100; Case 2 is argued only at 10; $p_j-\varepsilon$ in Case 3 needs $p_j \le 100$. The narration closes the list with six cases. |
| Slide 20 | "Every node has only one predecessor": immediate predecessor, and not the root. |
| Slide 43 | Announces "Multistage games and bargaining" as the next lecture. The Lecture 4 deck covers the Brexit case, credible threats, SPE and the definition of a finitely repeated game, and announces bargaining again (its slide 23); the Lecture 5 deck, "Repeated games", has none. A change of plan, not an error. |
| Slide 48 | Best response given only for $p_j \le 1$; for $p_j > 1$ it is 1, needed to complete the non-existence proof. |
| Tadelis Ex. 7.10(d) (p. 150) | Asks for an example where claim (c), behavioural to mixed, fails once player 2's two lower information sets are merged. None exists: every path crosses the merged set once, so multiplying the probabilities still works. What fails is mixed to behavioural (part 7, section 7.6). |
| Tadelis p. 163 | Prints $q_2 = 40$ as the reply to 20; it is 35. |
| Tadelis p. 165 fn. 3, Ex. 8.2 (p. 170) | Assume a mixed equilibrium of the war stage; none exists with the printed payoffs. |
| Tadelis p. 166 | "First" and "second" equilibrium are named in the reverse order of cases 1 and 2. |
| Tadelis Ex. 8.1 (p. 170) | Calls the game of Fig. 8.2 "sequential-move"; the figure is the voluntary battle of the sexes. |
| `Aula/advanced/lecture-03-advanced.tex`, line 69 | Points to Cabral §7.2, p. 167 for slides 4–6; the capacity argument is in Cabral §8.1, pp. 190–193. |
| `Listas/pratica-lecture-03.md`, line 43 | Says the capacity example has no exercise "among the four books' lists"; MWG 12.C.11, p. 432, is one. |

The last two were corrected on 2026-12-26.

## Empirical studies (outside the course books, checked at abstract level only)

- Kruse, Rassenti, Reynolds, Smith (1994), *Econometrica* 62(2):
  <https://www.econometricsociety.org/publications/econometrica/1994/03/01/bertrand-edgeworth-competition-experimental-markets>
- Noel (2007), *REStat* 89(2): <https://ideas.repec.org/a/tpr/restat/v89y2007i2p324-334.html>
- Huck, Müller, Normann (2001), *Economic Journal* 111: <https://ideas.repec.org/a/ecj/econjl/v111y2001i474p749-65.html>
- Levitt, List, Sadoff (2011), *AER* 101(2): <https://nber.org/papers/w15610>. Disagrees with the 69 per cent of
  Palacios-Huerta and Volij (2009) that Tadelis reports on p. 160.
- Nagin, Rebitzer, Sanders, Taylor (2002), *AER* 92(4): <https://nber.org/papers/w8811>
- Goolsbee, Syverson (2008), *QJE* 123(4): <https://www.nber.org/papers/w11072>
