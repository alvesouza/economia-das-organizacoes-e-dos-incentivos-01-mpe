---
tags: [video, lecture-02, explainer, script]
date: 2026-12-20
slug: aula-02-nash-equilibrium
---

# Narration — Lecture 2: Static games II, Nash equilibrium and mixed strategies

Spoken register: every symbol said in words. `[pause]` is real silence spliced into the clip
by `speechify-tts` (1.2 s). Every computed number is asserted in `check_numbers.py`. Act
markers are HTML comments, so the voice never reads them. Lecture 2 is a foundational class
(`rules/11_curso_programa.md`), so the narration goes beyond the deck: why each assumption is
needed, the common confusions, and think-aloud checks.

<!-- ACT I — What can rationality alone predict? -->

## BeatOpen — 100 s

In September twenty twenty-five, a large Brazilian bank, Itaú, dismissed employees who were working from home. Its monitoring software had found that their clock-in records did not match the activity on their computers. The bank workers' union estimated about a thousand dismissals.

Here is a question about that kind of policy. Suppose monitoring software gets cheaper. Half the price. Does the bank now monitor more?

It seems obvious that it should. Cheaper checking, more checking. But in equilibrium, the bank monitors exactly as often as before, one time in five. What falls is shirking, from one worker in ten to one in twenty. By the end of this lecture you will derive that in four lines, and you will see why it has to be so.

[pause]

Last class ended on a cube with two peaks. Ford's system sat on one peak and Toyota's on the other. General Motors could see the better peak every day, and still could not walk there one practice at a time.

That was one firm making many choices. Today the choices belong to different people. The worker decides whether to work. The manager decides whether to check. Each one is guessing what the other will do, and each guess changes the best thing to do.

To predict anything in that world we need one new idea. Here it is, and the whole lecture serves it. A Nash equilibrium is where the best responses cross. Everyone is right about everyone else, so nobody gains by moving alone. And when no such crossing exists in plain actions, the players mix, and each player's mix is set by the other player's payoffs.

Here is the road. First, what rationality alone can and cannot predict. Then Nash's idea, and what it delivers. Then firms that choose quantities, and firms that choose prices. Then players who randomise. And finally, back to the bank.

[pause]

## BeatRecap — 130 s

Start with what we already have. A game in normal form has three ingredients. A set of players, a set of strategies for each player, and a payoff function for each player. We write it as G, made of I, the S i, and the u i.

The payoff function is the key piece. It takes a whole profile, one strategy for every player, and returns a number for player i. So my payoff depends on what everybody does, not only on me. That is what makes it a game.

The prisoner's dilemma is the standard example. Two suspects are questioned in separate rooms. Each can stay mum, or fink on the other. Player one picks the row and player two picks the column. Payoffs are years in prison, written as negative numbers.

Look at player one. If player two stays mum, finking gives minus one instead of minus two. If player two finks, finking gives minus four instead of minus five. So fink is better whatever the other suspect does. Fink strictly dominates mum.

The same is true for player two. So both fink, and that profile is a strict dominant strategy equilibrium. Lesson one: a rational player never plays a strictly dominated strategy.

[pause]

But compare the cells. If both stayed mum, each would get minus two, better than minus four for both. Mum, mum Pareto dominates the equilibrium. Lesson two: individually rational choices can produce a socially bad outcome.

Then we iterated. If rationality is common knowledge, dominated strategies can be removed round after round. The strategies left after k rounds are those compatible with rationality and k minus one levels of belief in rationality.

Common knowledge is stronger than everyone being rational. It means everyone is rational, everyone knows that, everyone knows that everyone knows it, and so on without end. Each round of elimination uses one more layer of that tower. In the pharmacy game, three rounds left a single block, block four, for both chains. Each round needed one more level of I know that you know that I am rational.

Why did that work? Because the end blocks were dominated outright. A pharmacy on the edge of town loses customers to a neighbour one block in, whatever the rival does. Remove those, and the next blocks in become the new edges.

So far every prediction came from one source: what a rational player would never do. Which raises the question for this act. What if nothing is ever dominated?

## BeatBoS — 110 s

Here is a game where that happens. Alex and Chris want to meet tonight, but they cannot talk first. Alex prefers the opera. Chris prefers the football game. Above all, both want to be together.

Alex picks the row, Chris the column. Both at the opera gives Alex two and Chris one. Both at the football gives Alex one and Chris two. If they end up apart, each gets zero.

Is anything dominated? Take Alex. If Chris goes to the opera, opera is better for Alex, two against zero. If Chris goes to the football, football is better, one against zero. So neither strategy beats the other everywhere. The same holds for Chris. Iterated elimination removes nothing at all.

[pause]

So here is a tempting first answer. Each player is rational, so each simply goes where they like best. Alex goes to the opera. Chris goes to the football.

Look where that lands them. Opera for Alex, football for Chris. The top right cell of the matrix. Zero for both. The worst cell in the game.

And notice what went wrong. Neither player was irrational. Alex chose the best action given a belief, that Chris would come to the opera. Chris did the same, with the opposite belief. Both beliefs were wrong, and wrong in a way each of them could have foreseen.

Now try the polite version. Alex, knowing Chris loves football, decides to be generous and goes to the football. Chris, equally generous, goes to the opera. They land in the bottom left cell. Zero again. Kindness does not fix it either. What is missing is not good will. It is agreement about what the other will do.

[pause]

That is the whole problem of this lecture in one cell. Rationality tells us what a player does given a belief. It does not tell us which belief is right. A preference for the opera is not a prediction about Chris. To predict, we need a theory of beliefs, and that is what the rest of this act and the next one build.

## BeatBestResponse — 135 s

First, make the idea of acting on a belief precise. Fix what the others do, and call it s minus i. A strategy s i is a best response to s minus i if it pays at least as much as every other strategy of player i against s minus i.

On the next line, written as an inequality. u i of s i and s minus i is greater than or equal to u i of s i prime and s minus i, for every s i prime in S i.

There may be more than one best response, so we collect them. The best response correspondence, BR i of s minus i, is the set of all best responses of player i to s minus i.

And a strategy that is never in that set, whatever the belief, is called never a best response.

Why a correspondence and not a function? Because of ties. If two strategies pay the same against s minus i, both are best responses, and the set has two elements. We will meet a case where it has none at all.

Now mark the best responses in the matrix. A blue box for Alex, an orange box for Chris. If Chris goes to the opera, Alex's best response is opera. Box it. If Chris goes to the football, Alex's best response is football. Box it.

Now Chris. If Alex goes to the opera, Chris's best response is opera. If Alex goes to the football, Chris's best response is football.

[pause]

A rational player only plays strategies that are a best response to some belief. And with common knowledge of rationality we can iterate, removing every strategy that is never a best response, again and again. What survives are the rationalizable strategies.

In this game, every strategy is a best response to something. So every strategy is rationalizable, and rationalizability, like dominance, says anything can happen.

Check it for Alex's opera. It is a best response to the belief that Chris goes to the opera. And Chris going to the opera is itself a best response to Alex going to the opera. So the chain of beliefs supporting opera never breaks. The same holds for football, for both players.

One proposition connects this to last week. If a profile is the unique survivor of iterated elimination, each strategy in it is a best response to the others.

So the act's answer is this. Rationality alone predicts only when the game happens to be dominance solvable. In the Battle of the Sexes, it predicts nothing.

[pause]

<!-- ACT II — What makes a prediction stable? -->

## BeatNashDef — 130 s

So what extra assumption would pin down a prediction? Nash's answer is one demand. The beliefs must be correct.

Here is the definition. A Nash equilibrium is a profile s star such that, for every player i, and every strategy s i in S i, u i of s i star and s minus i star is at least u i of s i and s minus i star.

Read it slowly. Each player's equilibrium strategy is a best response to the others' equilibrium strategies. Nobody gains from a unilateral deviation. Unilateral matters. The test moves one player at a time and holds everyone else fixed.

In the matrix, that is easy to see. A Nash equilibrium is a cell with both boxes in it. Opera, opera has both. So does football, football. Those two cells turn green. The Battle of the Sexes has two Nash equilibria.

Check one of them out loud. At opera, opera, suppose Alex alone switches to football. She gets zero instead of two. Suppose Chris alone switches. He gets zero instead of one. Neither gains, so the profile holds.

[pause]

And the cell where our tempting answer landed, opera for Alex and football for Chris? It is rationalizable. But it is not a Nash equilibrium. At that cell, Alex would rather switch to football, and Chris would rather switch to the opera. Each player best responds to a belief that is false.

This also gives a practical recipe, sometimes called the underline method. In each column, mark the row player's best payoff. In each row, mark the column player's best payoff. The cells with two marks are the pure Nash equilibria.

So iterated elimination and rationalizability are about knowledge. They follow from common knowledge of rationality. Nash equilibrium is about stability. It asks for a profile where beliefs and actions agree.

That is a strong demand. Where would correct beliefs come from? From experience of playing before, from talking beforehand, or from a convention everyone has learned. The definition does not say which. It only says what must hold once beliefs are right.

There are three ways to read that stability. Self-fulfilling expectations: if everyone expects the profile, everyone plays it. A self-enforcing agreement: if the players had agreed on it, nobody would want to break it. And a social convention: a rule everyone follows because everyone else does.

None of these says how the players got there. Nash equilibrium is a prediction about where play can rest, not about the road that leads there.

## BeatNashIESDS — 120 s

How does this new idea relate to the old one? Two propositions, and the first has a proof worth writing out, line by line.

Proposition one. If s star is a Nash equilibrium, then s star survives iterated elimination of strictly dominated strategies.

Proof by contradiction. Suppose not. Then some part of s star is eliminated, and we take the first round k in which that happens, say to the strategy s i star.

Being eliminated in round k means s i star is strictly dominated by some s i prime, against every profile of the others still alive at round k minus one.

Now the key step. Nothing in s star was eliminated before round k. That is why we took the first round. So s minus i star is still alive at that point.

Apply the domination to that particular profile. u i of s i prime and s minus i star is strictly greater than u i of s i star and s minus i star.

But then s i star is not a best response to s minus i star. That contradicts s star being a Nash equilibrium. So no part of s star is ever eliminated.

Why does the proof need strict domination? Because a strict inequality against every surviving profile is what makes the deviation strictly profitable at s minus i star. A tie would prove nothing.

[pause]

Proposition two goes the other way, under a condition. In a finite game, if a single profile survives iterated elimination, that profile is a Nash equilibrium, and by proposition one, the only one. The proof follows the chain of strategies that eliminated each deviation, and finiteness makes the chain end at the survivor itself.

The prisoner's dilemma is the example. Iterated elimination leaves only fink, fink, and fink, fink is the unique Nash equilibrium. The two theories agree whenever elimination is decisive.

So we have a chain of inclusions. Nash equilibria sit inside the rationalizable profiles, which sit inside the survivors of iterated elimination. The inclusions run one way only. The Battle of the Sexes showed a rationalizable profile that is not Nash.

One caution. The proof only rules out strictly dominated strategies. A Nash equilibrium can use a weakly dominated strategy. We will meet one in the Bertrand model, and such equilibria are often considered less plausible.

## BeatTwoGames — 110 s

Two small games show what this concept does and does not deliver.

First, which side of the road to drive on. Each driver chooses left or right. Both left, or both right, gives each a payoff of one. A mismatch gives zero.

Iterated elimination removes nothing here. But mark the best responses, and two cells get both boxes. Left, left and right, right. Two Nash equilibria, two conventions. Nash equilibrium does not tell us which country drives on which side. It tells us that each convention, once in place, holds itself up. Nobody wants to be the only driver on the other side. Notice too that the two equilibria give exactly the same payoffs. Nothing in the game itself prefers one side of the road.

This is last class's lesson in a new form. Lecture one had two peaks inside one firm. Here the two peaks are between people, and no single driver can move a country from one to the other. Changing a convention takes everyone at once.

A common confusion is that the best equilibrium for everyone will be played. Nothing in the definition says so. If a game had a good equilibrium and a bad one, both would pass the same test.

So how do people pick one? Often by something outside the game. History, a law, a salient landmark, a habit everyone knows. These are called focal points. Nash equilibrium tells us which profiles can be focal. It does not tell us which one will be.

[pause]

Second, the prisoner's dilemma again. Mark the best responses. For player one, fink in both columns. For player two, fink in both rows. Only one cell has both boxes. Fink, fink is the unique Nash equilibrium.

And mum, mum still sits there, better for both. So a Nash equilibrium need not be efficient. Mum, mum fails the test because each suspect, alone, gains by finking. Stability and efficiency are different questions, and much of this course lives in the gap between them.

Keep the two tests apart. Pareto asks whether everyone could be better off together. Nash asks whether anyone could be better off alone.

## BeatSynergies — 120 s

Here is a game inside an organisation. It is Tadelis exercise five point ten, on page ninety-seven, and we solve it on screen.

Two division managers can each invest effort, e i, in a better working relationship. Investing is costly to each of them, but each manager gains more from his own effort when the other invests more. Manager i's payoff is a plus e j, times e i, minus e i squared.

Find manager i's best response. Hold e j fixed and differentiate with respect to e i. The first order condition is a plus e j minus two e i equals zero. The second derivative is minus two, so this is a maximum.

Solve for e i. The best response is e i equals a plus e j, over two.

Notice the slope. It is positive. The more the other manager invests, the more I want to invest. The efforts are complements, the same idea as last class, but now each manager chooses only his own.

The Nash equilibrium is the crossing of the two best responses. By symmetry, set e i equal to e j equal to e. Then e equals a plus e, over two. So e equals a. And since each line has slope one half, they cross exactly once. The equilibrium is unique.

[pause]

Put a number on it. Take a equal to two, a value chosen here. Each manager invests two and earns four. If both invested three instead, each would earn six. But if one manager alone moves to three, he earns three, less than four.

Check that number. With the other at two, his return is a plus two, which is four, per unit of effort. Four times three is twelve, minus nine for the cost, leaves three.

So both would gain from more effort together, and neither gains from more effort alone. Each manager ignores the benefit his effort gives the other.

That is the general pattern behind team effort. Whenever my action helps you, and I am paid only for my own outcome, I do less than we would agree on together. Later lectures ask what repeated relationships can do about it. Equilibrium is the crossing of best responses, and the crossing need not be good for the players.

[pause]

<!-- ACT III — Where do two quantity-setters meet? -->

## BeatCournotSetup — 95 s

Now strategies become numbers. Where do two firms that choose quantities end up?

Two firms produce the same good and choose outputs at the same time. The inverse demand is P of Q equals one hundred minus Q, where Q is total output. Each firm has a marginal cost of ten.

Three assumptions are hiding in that sentence. The good is homogeneous, so buyers care only about the price. The firms move at the same time. And the price is whatever clears the market once total output is known.

The normal form is short. The players are the two firms. A strategy is any output q i greater than or equal to zero. And the payoff is profit. Firm i earns the price minus ten, times its own output. Written out, one hundred minus q i minus q j, times q i, minus ten q i.

Notice where the interaction sits. Firm j's output enters firm i's profit only through the price. Every unit my rival sells pushes my price down by one.

Two benchmarks frame the answer. A monopolist sets marginal revenue equal to marginal cost, and produces forty-five. Perfect competition drives the price down to marginal cost, ten, so total output is ninety. Twice the monopoly output.

Where does forty-five come from? Revenue is one hundred minus Q, times Q. Marginal revenue is one hundred minus two Q. Set it equal to ten, and Q is forty-five, at a price of fifty-five.

[pause]

So where does a duopoly fall? Here is a tempting first answer. The two firms are identical and they are not stupid. They see that the monopoly output maximises total profit. So each produces half of it, twenty-two and a half. Keep that guess in mind. We will test it against the definition.

## BeatCournotBR — 100 s

To find the equilibrium, first find each firm's best response. Write the general case, with inverse demand a minus b Q and marginal cost c.

Given q j, firm i chooses q i to maximise a minus c minus b times q i plus q j, all times q i.

Differentiate with respect to q i and set it to zero. The first order condition is a minus c, minus two b q i, minus b q j, equals zero. The second derivative is minus two b, which is negative, so the condition finds a maximum.

Solve for q i. q i equals a minus c over two b, minus one half of q j. And a minus c over two b is exactly the monopoly output, q m. So the best response is q m minus half of q j. A firm facing a rival acts like a monopolist on the demand the rival leaves over.

In our example, the condition reads ninety minus two q i minus q j equals zero. So firm one's best response is forty-five minus half of q two.

Check the two ends. If firm two produces nothing, firm one's best response is forty-five, the monopoly output. Of course. With no rival, firm one is a monopolist. If firm two produces sixty, firm one's best response is forty-five minus thirty, fifteen.

[pause]

Output cannot be negative. Once the rival produces ninety or more, the formula would go below zero, so the best response is the corner, zero.

Now draw it. Firm one's output on the horizontal axis, firm two's on the vertical. Firm one's best response starts at forty-five when firm two produces nothing, and falls to zero when firm two produces ninety.

The slope is negative. The more my rival produces, the less I want to produce. Compare the two managers a minute ago, whose best responses sloped up. Quantities here are strategic substitutes. Their efforts were strategic complements.

## BeatCournotNash — 105 s

Now draw firm two's best response, the mirror image. Firm two produces forty-five minus half of q one.

A Nash equilibrium is a pair of mutual best responses. On the graph, it is where the two lines cross. Anywhere else, at least one firm is off its own line, so it wants to move.

Write the two conditions. q one equals forty-five minus half of q two. q two equals forty-five minus half of q one. By symmetry, both outputs are equal at the crossing. Call the common value q.

Then q equals forty-five minus half of q. Add half of q to both sides. Three halves of q equals forty-five. So q equals thirty. In general, two thirds of the monopoly output.

[pause]

Check it. If firm two produces thirty, firm one's best response is forty-five minus fifteen, which is thirty. It is a fixed point.

Read off the market. Total output is sixty. The price is one hundred minus sixty, forty. Each firm earns forty minus ten, times thirty, which is nine hundred.

And sixty sits between the benchmarks. More than the monopoly's forty-five, less than competition's ninety.

There is a second road to the same point. Use iterated elimination on outputs. No firm ever produces more than forty-five, because forty-five is the best response even to a rival who produces nothing. So the box shrinks to between zero and forty-five.

Knowing that, no firm produces less than twenty-two and a half, the best response to forty-five. Then no more than thirty-three and three quarters. Then no less than twenty-eight and one eighth. The boxes close in, one round at a time, on thirty.

So in this game the two theories agree. The rationalizable outputs and the Nash equilibrium are the same point, thirty each.

Why did elimination work here and fail in the Battle of the Sexes? Because each round here cuts the box by half its width. The best responses are flat enough that beliefs get squeezed toward one point.

## BeatCartel — 95 s

Now test the tempting answer. Suppose the two firms form a cartel and each produces half the monopoly output, twenty-two and a half.

Total output is forty-five and the price is fifty-five. Each firm earns forty-five times twenty-two and a half, one thousand and twelve and a half. That beats the nine hundred of the Nash equilibrium.

But is it self-enforcing? Ask what firm one's best response to twenty-two and a half is. It is forty-five minus half of twenty-two and a half, which is thirty-three and three quarters.

At that output the price falls to forty-three and three quarters. The deviator earns about one thousand one hundred and thirty-nine. The loyal firm drops to about seven hundred and fifty-nine.

Think it through for the deviator. Its margin is forty-three and three quarters minus ten, which is thirty-three and three quarters. Times its output, thirty-three and three quarters, that is about eleven hundred and thirty-nine.

[pause]

So the cartel split is not a mutual best response. Our tempting answer fails the definition.

Now shrink the game to two choices. Each firm can produce the cartel share, twenty-two and a half, or the Cournot output, thirty. Fill in the four cells. Both at the cartel share, a thousand and twelve and a half each. Both at thirty, nine hundred each. One at thirty against a loyal rival, eleven hundred and twenty-five, while the loyal rival gets eight hundred and forty-three and three quarters.

Thirty is better whatever the rival does. It is the prisoner's dilemma again, with firms instead of suspects. Gibbons problem one point five, on page forty-nine, asks you to build exactly this game.

In a game played once, the cartel collapses. Whether repetition can hold it together is a question for the lectures on repeated games.

## BeatNFirms — 85 s

What happens with more firms? Take n identical firms. Each firm's best response is q m minus half of the sum of all the other firms' outputs.

In equilibrium that holds for every firm. Now a small trick. Add half of q i to both sides, and multiply by two. q i equals two q m minus the sum of the others, minus q i. That is, q i equals two q m minus total output Q.

Now add this up over all n firms. The left side becomes Q. The right side becomes two n q m minus n Q.

Solve. Q equals two n over n plus one, times q m. And each firm produces two q m over n plus one.

[pause]

Put in our numbers, with q m equal to forty-five. One firm produces forty-five, the monopoly. Two firms produce sixty in total, the duopoly we found. Three firms produce sixty-seven and a half. Nine firms produce eighty-one.

Check the formula against the duopoly. Two times two over three, times forty-five, is sixty. It matches.

As n grows, total output approaches ninety, the competitive output, and the price approaches marginal cost. With many firms, Cournot competition becomes perfect competition. Tadelis exercise five point eight asks for exactly this limit.

The reason is simple. Each firm worries only about the price drop on its own output. With many firms, each one's output is small, so that worry almost vanishes, and each firm behaves almost like a price taker.

The act's answer is now complete. With quantities as strategies, equilibrium is the crossing of best response lines, and it sits between monopoly and competition.

[pause]

<!-- ACT IV — What if they set prices instead? -->

## BeatBertrandSetup — 105 s

In many markets firms do not choose quantities. They choose prices. Does that change the answer?

Keep the same market. Demand at price p is one hundred minus p, and both firms have marginal cost ten. Now each firm names a price, at the same time.

Consumers care only about price, so they buy from the cheaper firm. If the two prices are equal, the firms split the market in half. The firm with the higher price sells nothing. And each firm can serve the whole market at the price it names.

The even split is a convenient assumption. Nothing important hangs on the exact share, as long as each firm gets less than the whole market at a tie.

A monopolist here would charge the price that maximises p minus ten, times one hundred minus p. That is fifty-five, which sells forty-five units and earns two thousand and twenty-five. The same forty-five as before, as it must be.

To see where fifty-five comes from, differentiate. The derivative of p minus ten, times one hundred minus p, is one hundred and ten minus two p. It is zero at fifty-five.

[pause]

Now draw firm i's payoff as a function of its own price, holding the rival's price fixed at forty.

Below forty, firm i takes the whole market, so it earns the full profit curve. That curve rises all the way up to forty, where it would reach one thousand eight hundred.

Exactly at forty, the firms tie and split the market. Firm i earns half of that, nine hundred. That is a single point.

Above forty, firm i sells nothing. Its profit drops to zero and stays there.

So the payoff has a cliff, exactly at the rival's price. A tiny price cut wins the whole market.

Compare it with Cournot. There, profit changed smoothly when the rival's output changed, so we could differentiate. Here, profit jumps. Calculus will not find the answer. We have to reason with cases. Everything in this act comes from that cliff.

## BeatBertrandBR — 110 s

Read firm i's best response off the cliff, one case at a time.

Case one. The rival charges a price below cost. Then any price that matches or undercuts it sells at a loss. Firm i is better off pricing above the rival and selling nothing. So every price above the rival's is a best response.

Think it through with a number. The rival charges five. If firm i also charges five or less, it sells at a loss of at least five per unit. If it charges anything above five, it sells nothing and loses nothing. Zero beats a loss.

Case two. The rival charges exactly cost, ten. Undercutting means a loss. Matching or pricing above earns zero. So every price of ten or more is a best response.

[pause]

Case three, the strange one. The rival charges a price between cost and the monopoly price, like forty. Firm i wants to undercut, and to undercut by as little as possible. Thirty-nine earns more than thirty-eight. Thirty-nine point nine earns more than thirty-nine. There is always a higher price, still below forty, that earns more.

So the profit gets closer and closer to one thousand eight hundred, and never reaches it. There is no best response at all. The best response correspondence is empty.

Case four. The rival charges more than the monopoly price, say seventy. Now firm i can charge the monopoly price itself, fifty-five, and still undercut. So the unique best response is fifty-five.

Notice how different this is from Cournot. There, a small change in the rival's choice moved my best response a little. Here, a rival price of forty and a rival price of forty point one lead to the same answer, just below it, and a rival price at cost changes everything.

[pause]

So best responses need not be unique, as in case two, and they need not even exist, as in case three. A best response is a set, and the set can be empty. That is why we cannot draw two lines and look for a crossing here. We have to reason case by case.

## BeatBertrandUnique — 150 s

Now look for the Nash equilibrium. Start with a candidate. Both firms charge marginal cost, ten.

Suppose firm two charges ten. By case two, any price of ten or more is a best response for firm one. In particular, ten is. The same argument holds for firm two. So ten, ten is a Nash equilibrium. Each firm earns zero.

Notice something. Pricing at cost is weakly dominated. Any higher price at which demand is positive does at least as well against every rival price, and strictly better against some. So this is the weakly dominated equilibrium promised earlier.

Is it the only one? The proof has two steps.

Step one. In any equilibrium, the two prices are equal. Suppose firm one charges more than firm two. If firm two's price is below cost, firm two makes a loss, and could earn zero by pricing above firm one. If firm two prices at cost, it earns zero, and could earn a profit by matching firm one. If firm two prices above cost, firm one sells nothing, and could earn a profit by pricing between cost and firm two's price.

Put numbers on the last case. Firm one at fifty, firm two at forty. Firm one sells nothing. If it moved to thirty-nine, it would sell sixty-one units at a margin of twenty-nine, a positive profit. So fifty, forty cannot be an equilibrium.

[pause]

Step two. The common price equals cost. If both charge the same price above cost, firm one could shade its price just below and take the whole market instead of half. If both charge below cost, both lose money, and each would rather price higher and sell nothing.

With numbers again. Both at forty, each sells thirty and earns nine hundred. Firm one moves to thirty-nine point nine nine, sells about sixty, and earns almost eighteen hundred. Nearly double. So any common price above cost is undercut, and the undercutting only stops where there is no margin left to win.

So ten, ten is the unique Nash equilibrium. Two firms are enough to produce the competitive outcome. Price equals marginal cost, and profits are zero.

[pause]

This is the Bertrand paradox. Three assumptions carry it. The products are identical. The choices are simultaneous. And each firm can serve the whole market. Relax any one of them, and prices rise above cost.

Think about the last one. If a firm can serve only part of the market, undercutting no longer wins everything. The rival keeps the customers the cheap firm cannot serve, so the price war stops before cost. Gibbons problem one point seven, on pages forty-nine and fifty, asks you to prove this uniqueness yourself.

In real markets, two firms usually do earn profits. The paradox is a lesson about assumptions, not a forecast. When you see positive margins in a duopoly, ask which of the three assumptions has failed.

## BeatCournotOrBertrand — 105 s

Put the two models side by side, in the same market.

A monopoly, or a perfect cartel, charges fifty-five, sells forty-five, and earns two thousand and twenty-five.

Cournot duopoly charges forty, sells sixty, and each firm earns nine hundred.

Bertrand duopoly charges ten, sells ninety, and each firm earns zero. Exactly the competitive outcome.

[pause]

These are not two solution concepts. Both are Nash equilibria. What differs is the game, and in particular, the variable each firm commits to. A common confusion is to speak of a Cournot equilibrium and a Bertrand equilibrium as if they were different ideas. They are one idea, applied to two games.

And the slopes differ too. A Cournot best response falls as the rival produces more. A Bertrand best response, where it exists, rises as the rival charges more.

So which model fits a market? It depends on what is harder to adjust. When capacity is hard to change and the price adjusts to fill it, as with cars, cement, steel or commodities, quantity is the strategic choice. That is Cournot. When output can expand at almost no cost, as with software and other digital goods, the price is the strategic choice. That is Bertrand.

Cournot hides a step here. Firms commit to quantities, and then the price is whatever sells that output. Bertrand has no such step. Firms commit to prices, and then serve whoever comes.

In both models, the Nash equilibrium produces more than a cartel would. But the Bertrand prediction is far more extreme.

Read the table down the price column. Fifty-five, forty, ten. Each step down is a step away from the cartel, and the only thing that changed between the last two rows is the variable the firms choose.

And remember the cartel row. Both models start from the same temptation as the prisoner's dilemma. Each firm would like the cartel to hold, and each, alone, gains by breaking it.

So the act's answer is this. Same concept, different game, very different market.

[pause]

<!-- ACT V — Can a rational player be unpredictable? -->

## BeatMixedDef — 95 s

Back to Alex and Chris. They had two equilibria, but in both, each player knows exactly what the other does. Is there an equilibrium where nobody is sure?

To ask that, we let players randomise. A mixed strategy for player i is a probability distribution over the pure strategies, S i. We write it sigma i. The set of all of them is called delta of S i.

A pure strategy is just the special mix that puts probability one on a single action. So everything we did with pure strategies is still here, as a corner of something larger.

Why would anyone randomise? To avoid being predictable. A goalkeeper who always dives left is easy to beat, and so is a manager who always checks on Mondays.

With mixed strategies, players care about expected payoffs. Each pure profile is weighted by the probability that it happens.

In symbols, player i's payoff from a mixed profile is a sum over all pure profiles. Each term is the product of the probabilities that each player plays their part, times u i of that pure profile. Players randomise independently, so the probabilities multiply.

[pause]

Make it concrete. Let Chris go to the opera with probability q, and to the football with probability one minus q.

If Alex goes to the opera, she gets two when Chris is there, and zero otherwise. Her expected payoff is two q.

If Alex goes to the football, she gets zero when Chris is at the opera, and one when Chris is at the football. Her expected payoff is one minus q.

Two straight lines in q. Their crossing decides everything Alex does.

Try one value. If q is one half, the opera gives Alex one, and the football gives one half. So against a fair coin, Alex goes to the opera.

## BeatAlexBR — 100 s

Draw them. The probability q runs along the horizontal axis, from zero to one. Expected payoff goes up the vertical axis.

The opera line, two q, starts at zero and rises to two. The football line, one minus q, starts at one and falls to zero.

Where do they cross? Set two q equal to one minus q. Add q to both sides. Three q equals one. So q equals one third. At that point both lines give two thirds.

Check it. Two times one third is two thirds. One minus one third is two thirds. The lines meet.

[pause]

Read the best response off the picture. If q is below one third, the football line is higher, so Alex goes to the football. If q is above one third, the opera line is higher, so Alex goes to the opera. And exactly at one third, both actions pay the same, so any mix is a best response.

Now let p be the probability that Alex goes to the opera, and draw Alex's best response in a new square. q across, p up.

For q below one third, p equals zero. That is the bottom edge. At q equal to one third, p can be anything from zero to one. That is a vertical segment. For q above one third, p equals one. That is the top edge.

This is a correspondence again, drawn as a picture. At every q but one, it has a single value. At q equal to one third, it is the whole interval from zero to one.

[pause]

So Alex's best response is a staircase in the square, with its one vertical step at q equal to one third. Remember where that third came from. It came from Alex's payoffs, and it describes Chris's behaviour.

This is the point students most often get backwards. The step in Alex's best response sits at a probability chosen by Chris.

## BeatIndifference — 105 s

Before drawing Chris, state the rule that makes mixed equilibria computable. It is called the principle of indifference.

First, a name. The support of sigma i is the set of pure strategies that sigma i plays with positive probability.

Now the statement. A mixed profile sigma star is a Nash equilibrium if and only if, for every player, two conditions hold.

Condition one. Every pure strategy in the support earns the same expected payoff, equal to the player's equilibrium payoff.

Condition two. No pure strategy outside the support earns more.

[pause]

The proof runs in both directions. First, indifference implies Nash. Take any mix sigma i prime. Its payoff is an average of pure strategy payoffs, weighted by sigma i prime.

By conditions one and two, each of those pure payoffs is at most the equilibrium payoff. So the average is at most the equilibrium payoff too. No mix does better. That is a Nash equilibrium.

Now Nash implies indifference. Suppose condition one fails. Then two strategies in the support earn different payoffs. Take the probability on the worse one and move it onto the better one.

That new mix earns strictly more than sigma i star. So sigma i star was not a best response, a contradiction. Condition two follows the same way.

Condition two matters too. A player who is indifferent between two actions is not yet in equilibrium if a third action, outside the mix, pays strictly more. Then the whole mix should move to that third action.

[pause]

Here is the practical consequence, and the most common mistake. If a player mixes in equilibrium, he must be indifferent between the actions he mixes over. And what makes him indifferent is the other player's mix. So my probabilities are chosen to make you indifferent, not me.

Check it on the Battle of the Sexes. When Chris plays the opera with probability one third, Alex's opera pays two thirds and her football pays two thirds. So any mix is a best response for Alex, including the one that keeps Chris indifferent.

## BeatAllEquilibria — 105 s

Now Chris. Let Alex go to the opera with probability p.

If Chris goes to the opera, he gets one when Alex is there, and zero otherwise. His expected payoff is p.

If Chris goes to the football, he gets zero when Alex is at the opera, and two when Alex is at the football. His expected payoff is two times one minus p.

Chris is indifferent when p equals two minus two p. Add two p to both sides. Three p equals two. So p equals two thirds.

[pause]

Draw Chris's best response in the same square. For p below two thirds, Chris goes to the football, so q equals zero. That is the left edge. At p equal to two thirds, any q. That is a horizontal segment. Above two thirds, q equals one, the right edge.

Now look for crossings. There are three.

The bottom left corner. Both go to the football. The top right corner. Both go to the opera. These are the two pure equilibria we already had.

And one more, in the middle. Alex goes to the opera with probability two thirds, and Chris with probability one third. A mixed equilibrium.

[pause]

Notice the pattern. Alex's probability, two thirds, came from Chris's indifference, which is built from Chris's payoffs. And Chris's one third came from Alex's payoffs.

How good is this third equilibrium? Each player expects two thirds. That is less than either player gets in either pure equilibrium. They end up apart with probability five ninths.

Check that number. Opera for Alex and football for Chris happens with probability two thirds times two thirds, four ninths. Football for Alex and opera for Chris, one third times one third, one ninth. Together, five ninths.

So randomising here is not a clever plan. It is what happens when neither player can count on the other. The mixed equilibrium is stable, but it wastes more than half the evenings. Tadelis exercise six point one, on page one hundred and twenty-three, asks for exactly this analysis.

## BeatExistence — 65 s

What does it mean to mix? There are three common readings.

Beliefs. Sigma minus i describes what player i believes the others will do, not a coin anyone flips.

Frequencies. In repeated interactions, the mix is how often each action is chosen in the long run.

Populations. The mix is the share of a large population that uses each action.

[pause]

Mixing also settles a question we have been avoiding. Does every game have an equilibrium?

Nash proved in nineteen fifty that every finite normal form game has a Nash equilibrium in mixed strategies. Since a pure profile is just a degenerate mixed profile, the equilibrium might be pure. But it always exists.

The theorem is sufficient, not necessary. Cournot has infinitely many strategies and still a pure equilibrium.

Why does mixing help? With probabilities, a best response has no gaps. At the point of indifference the staircase climbs straight up, so two staircases in a square cannot slip past each other. Pure strategies alone can miss, as the bank is about to show.

So the act's answer is yes. A rational player can be unpredictable, and in a finite game, some crossing of best responses always exists, possibly a mixed one.

[pause]

<!-- ACT VI — How much should a firm monitor? -->

## BeatWorkShirk — 120 s

Now back to the bank. How much should a firm monitor, and how much shirking should it expect?

A remote employee chooses to work or to shirk. At the same time, the manager chooses to monitor or not. A shirker who is caught loses the wage.

The parameters are the ones from class. The wage w is ten. The employee's cost of effort, g, is two. The value of the employee's output to the firm, v, is twenty. And the cost of monitoring, h, is one.

The story behind these numbers is simple. The firm values the employee's work at twenty and pays ten for it. Effort costs the employee two. Checking costs the manager one, whether or not anything is found.

Fill in the matrix. The employee picks the row, the manager the column. If the employee works, she earns the wage minus effort, eight, whether monitored or not. The manager gets twenty minus ten, minus one if he monitors. Nine with monitoring, ten without.

If the employee shirks and is caught, she earns zero and the manager pays one for monitoring. If she shirks and is not caught, she keeps the wage, ten, and the firm loses ten.

[pause]

Is there a Nash equilibrium in pure strategies? Follow the best responses around the matrix.

If the employee works, the manager prefers not to monitor. If the manager does not monitor, the employee prefers to shirk. If the employee shirks, the manager prefers to monitor. And if the manager monitors, the employee prefers to work.

Check one arrow. If the manager does not monitor, working pays eight and shirking pays ten. So the employee shirks. Each of the four arrows is a comparison of two numbers in one row or one column.

The arrows chase each other in a circle. No cell is a mutual best response. So the only equilibrium is mixed.

Notice what the circle means. Whatever one player is expected to do for sure, the other exploits it. A predictable manager invites shirking, and a predictable worker invites a manager who never checks.

The book has the same game in a different calibration. Tadelis exercise six point four, on pages one hundred and twenty-three and one hundred and twenty-four, calls it monitoring, and asks you to draw both best responses.

## BeatMonitorSolve — 110 s

Use the principle of indifference, and remember the rule. Each player's probability is chosen to make the other indifferent.

Start with the employee. Let m be the probability that the manager monitors.

Working pays w minus g for sure.

Shirking pays zero when monitored and w when not. So it pays one minus m, times w.

The employee is indifferent when w minus g equals one minus m, times w. Divide by w, and solve for m. m star equals g over w. With our numbers, two over ten, which is zero point two.

[pause]

Now the manager. Let s be the probability that the employee shirks.

Monitoring pays one minus s, times v minus w, minus h. The cost h is paid whatever the employee does.

Not monitoring pays one minus s, times v minus w, minus s times w. The loss w happens only if she shirks.

Set them equal. The first terms cancel. What remains is h equals s times w. So s star equals h over w. With our numbers, one over ten, which is zero point one.

[pause]

Check it. With monitoring at zero point two, shirking pays zero point eight times ten, which is eight, exactly what working pays. With shirking at zero point one, the manager earns eight whether he monitors or not.

Now read the two formulas again. The monitoring rate, g over w, contains the employee's cost of effort. The shirking rate, h over w, contains the manager's cost of monitoring. Each probability is pinned down by the other player's payoffs.

One more check, on the assumptions. These are probabilities, so they must lie between zero and one. That needs g below w, so that the wage covers the cost of effort, and h below w, so that catching a shirker is worth the cost of looking.

Why would a manager ever monitor, if monitoring costs money and the manager is indifferent anyway? Because a manager known never to monitor faces a workforce that always shirks. The monitoring rate is not chosen for the manager's sake. It is what keeps the employee willing to work.

## BeatPolicy — 125 s

Now the question from the start. The firm buys cheaper software, and h falls from one to one half.

Shirking is h over w. It falls from zero point one to zero point zero five. Half as much shirking.

Monitoring is g over w. There is no h in it. It stays at zero point two.

[pause]

Here is the intuition. Cheaper monitoring makes the manager more willing to monitor. In equilibrium the manager must stay indifferent, so something else has to give. The employee shirks less, until monitoring is again only just worth it. Cheaper monitoring is absorbed by the employee's behaviour, not by the manager's.

And the firm does gain. With shirking at zero point zero five, the manager's expected payoff rises from eight to nine.

The employee's expected payoff does not move. It is w minus g, eight, before and after. Whatever she does in a mix, she earns what working earns. The whole gain from cheaper software goes to the firm.

Draw it in the square. Shirking across, monitoring up. The employee's best response steps across at monitoring zero point two. The manager's best response steps up at shirking zero point one. They cross once, the mixed equilibrium.

When h falls, the manager's step slides left, to zero point zero five. The employee's step does not move. The crossing slides left with it.

[pause]

Now a raise. The wage goes from ten to twenty. Shirking becomes one over twenty, zero point zero five. Monitoring becomes two over twenty, zero point one. A higher wage cuts both, because getting caught now costs more.

And what if monitoring cost more than the wage? Then catching a shirker would never pay for the check. The manager would never monitor, and the employee would always shirk. The formula h over w would exceed one, which is the model telling you the mixed equilibrium is gone.

Which policy would you recommend? And which assumptions would you question in the bank's case? The game is played once, and both choose at the same time. Getting caught costs only one wage, with no reputation and no career. And the manager monitors one worker, not a thousand. Each of those is a place where the real case may differ from the model.

That is the job of a model like this one. Not to settle the policy, but to tell you which number moves which behaviour, and why.

## BeatClose — 110 s

So what did we build today?

Six acts, six answers. Rationality alone predicts only when the game is dominance solvable. Nash equilibrium adds correct beliefs, and it need not be efficient. With quantities, it lies between monopoly and competition. With prices, it collapses to cost. With mixing, an equilibrium always exists. And at the bank, cheaper monitoring cuts shirking, not monitoring.

A best response is the best action given a belief. A Nash equilibrium is a profile of best responses to correct beliefs. In Cournot, the crossing was thirty each. In Bertrand, it was marginal cost. In the Battle of the Sexes, there were two pure crossings and a mixed one. And at the bank, monitoring zero point two and shirking zero point one.

[pause]

Here is the picture to keep. The square, with two staircases. The employee's step across at zero point two. The manager's step up at zero point one. One green crossing. And when monitoring gets cheaper, the manager's step slides, the crossing slides with it, and monitoring stays where it was.

Equilibrium is where best responses cross. And each player's mix is set by the other player's payoffs.

If you remember one sentence from today, make it that one. It explains the conventions, the cartels that collapse, the price wars, and the bank.

[pause]

Everything today was simultaneous. Nobody saw the other's move before choosing. Once players move in turns, some Nash equilibria rest on threats nobody would carry out, and we will need a sharper test.

Before next class, read Tadelis, section four point three, and chapters five and six, pages sixty-nine to one hundred and twenty-six. Then Gibbons, sections one point one to one point three. Try Tadelis exercises five point two and five point three, on page ninety-five, six point one, and six point four on monitoring, on pages one hundred and twenty-three and one hundred and twenty-four. And Gibbons problems one point three, one point five and one point seven.

Next time: dynamic games, and the question of which threats are credible.
