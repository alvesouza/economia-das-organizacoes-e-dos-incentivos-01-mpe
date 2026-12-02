## Lecture 9 (added 2026-12-02, items 81-90)

Block 9 follows the real slides of Lecture 9 (`Aula/Lecture09.pdf`: mechanisms as Bayesian games,
direct revelation, the revelation principle, IC and IR; screening by a monopolist with two buyer
types). Per lecture: `lista-reais-lecture-09.pdf`, solutions `lista-reais-lecture-09-solutions.pdf`
(source `lista-reais-lectures-01-05-solutions/lecture-09.tex`, items `\itemsix` in `sol-items.tex`).
Macros: `preamble-09.tex` (`\rowsix`, `\pathix`, and `\howtouse`/`\tablenote` renewed to cover
blocks 6-9 and Cabral).

Statements are not retyped: each item `\input`s the fragment that `Listas/make_statements.py 9`
generates from `pratica-lecture-09.md` (`pratica-lecture-09-solutions/stmt/item-NN.tex`); the
practice list has the same ten items in the same order. Status `new-90` = added in this version.
Checks in `check_I_L09.py`.

### Lecture 9: Mechanism design and screening

| L# | All# | Exercise | Slug | Level | Diff. | Status | From |
|---|---|---|---|---|---|---|---|
| 1 | 81 | Tadelis 14.1 | `tadelis-14-1` | Found. | 1 | new-90 | pratica-09 #1 |
| 2 | 82 | MWG 23.B.3 | `mwg-23-b-3` | Found. | 2 | new-90 | pratica-09 #2 |
| 3 | 83 | Cabral 6.10 | `cabral-6-10` | Found. | 2 | new-90 | pratica-09 #3 |
| 4 | 84 | Cabral 6.11 | `cabral-6-11` | Exam | 3 | new-90 | pratica-09 #4 |
| 5 | 85 | Cabral 6.14 | `cabral-6-14` | Exam | 3 | new-90 | pratica-09 #5 |
| 6 | 86 | MWG 23.B.2 | `mwg-23-b-2` | Exam | 3 | new-90 | pratica-09 #6 |
| 7 | 87 | Muñoz-Garcia Ch. 9 Ex. 8 | `munoz-garcia-9-8` | Exam | 4 | new-90 | pratica-09 #7 |
| 8 | 88 | Cabral 6.15 | `cabral-6-15` | Exam | 4 | new-90 | pratica-09 #8 |
| 9 | 89 | MWG 14.C.7 | `mwg-14-c-7` | Adv. | 4 | new-90 | pratica-09 #9 |
| 10 | 90 | MWG 23.B.4 | `mwg-23-b-4` | Adv. | 5 | new-90 | pratica-09 #10 |

Tadelis §14.5 has a single exercise (14.1), so the block draws on Cabral §6.2-6.3 (versioning,
menus of two-part tariffs), MWG §14.C and §23.B, and the one screening exercise of Muñoz-Garcia.
Not chosen on purpose: MWG 14.C.8 (item 87 in MWG's wording), MWG 23.B.1 (Tadelis 14.1 in MWG's
notation), MWG 23.C-23.F (graduate-level characterizations), MWG 14.C.6/14.C.9 (build on
competitive screening, §13.D). Printed answers corrected in the solutions: Cabral 6.15(d) (total
surplus falls from (b) to (c)) and the cost threshold in Muñoz-Garcia's answer to Ch. 9 Ex. 8.
