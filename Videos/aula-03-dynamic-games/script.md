---
tags: [video, lecture-03, explainer, script]
date: 2026-12-25
slug: aula-03-dynamic-games
---

# Narration — Lecture 3: Dynamic games, backward induction and subgame perfection

Spoken register: every symbol said in words. `[pause]` is real silence spliced into the clip by
`speechify-tts` (1.2 s). Every computed number is asserted in `check_numbers.py`. Act markers are HTML
comments, so the voice never reads them. Lecture 3 is a foundational class: the narration goes beyond the
deck. Mixed strategies and the work-or-shirk mini case, also in the deck, were covered in the Lecture 2 video.

<!-- ACT I — What changes when the moves take turns? -->

## BeatOpen — 90 s

October, nineteen sixty-two. An American spy plane crosses Cuba and brings back photographs. On the ground there are Soviet missile sites, half built, and within range of Washington.

President Kennedy can ignore them. Or he can escalate, and send warships to ring the island. If he escalates, Khrushchev can back down. Or he can refuse. And if he refuses, both men stand one step from a war that destroys both countries.

Kennedy's message amounts to this. Back down, or we both pay dearly. Should Khrushchev believe him?

[pause]

We know what happened. The warships went out, and the missiles went home. The war never came.

And here is the strange part. By the end of this lecture you will compute that the war that never came is exactly what decided the crisis. What each side would have done in it settled every step before it.

Last class, everybody chose at the same moment. Today the moves take turns. Here is the idea the whole lecture serves. A strategy must say what you would do everywhere, even in places your own plan never reaches. Because what you would do there is what holds everyone here. And a plan deserves belief only if, in every one of those places, you would really carry it out.

Here is the road. First, how to draw a game that takes time. Then, what a plan is. Then, which plans are believable. Then firms, moving one after the other. And at the end, back to October.

## BeatPhoneCall — 100 s

First question. What changes when the moves take turns? Start small, with Alex and Chris again. They want to spend the evening together. Alex prefers the opera, and Chris prefers the football. Together at the opera pays Alex two and Chris one. Together at the football pays one and two. Apart, both get zero.

Last class they chose at the same moment. We found two equilibria in pure strategies and one in mixed, and nothing in the game told us which one to expect.

Now change one detail. Alex finishes work at three o'clock. Chris finishes at five. So Alex can cross the city first, and at a quarter to five, phone Chris. I am here.

[pause]

What should Chris do? Suppose the call comes from the opera. Chris would rather watch football, but football alone pays zero. The opera with Alex pays one. So Chris goes to the opera. Suppose the call comes from the stadium. That one is easy. Football together pays two.

So wherever the call comes from, Chris follows. And at three o'clock Alex can already work this out. Opera, Chris follows, and Alex gets two. Football, Chris follows, and Alex gets one. Alex goes to the opera.

The same two people. The same four outcomes. The same payoffs. Last week there were three possible answers. Today there is one.

Notice who paid for it. Chris now knows more than last week, and the football evening is gone. In a game, knowing more can hurt you, if the others know that you know.

So we need a picture that shows who moves when, and who knows what.

## BeatTree — 100 s

The picture is a tree. It starts at a single node, the root. That is Alex at three o'clock. From the root grows one branch for each thing Alex can do. Opera. Football.

Each branch ends at a new node, and there Chris moves. Two branches again, small o and small f. Capital letters for the first mover, small letters for the second, so we never mix them up.

Then the story ends. The last nodes are called terminal nodes, and under each one we write the payoffs, Alex first and Chris second. Two and one. Zero and zero. Zero and zero. One and two.

What makes this a tree? There is one root. Every other node has exactly one node just before it. So from the root to any ending there is one path, and only one.

[pause]

Why insist on that? Look at the two endings that pay zero. In one, Alex sits alone at the opera. In the other, Alex sits alone at the stadium. The payoffs are the same, and the stories are not. The tree keeps them apart, because a node is not a place. A node is a whole history, everything that has happened so far.

Somebody who is not a player can move too. If rain decides whether the match is played, we give that node to Nature, and write probabilities on its branches.

So a game in extensive form has three parts. The players. Their payoffs at every ending. And the tree, with what each player knows when the turn comes. All of it is common knowledge. And what each player knows is the one thing we have not drawn yet.

## BeatInfoSets — 105 s

Here is a puzzle. In last week's game they chose at the same moment. Can a tree draw that? In a tree, somebody always goes first.

Put Alex first anyway. Alex chooses, and then Chris chooses. But this time the phone is dead. Chris stands at one of these two nodes, and cannot tell which one.

So we draw an oval around both. The oval is called an information set. It says that Chris knows the play has arrived somewhere inside it, and knows nothing more.

[pause]

Now put the two games side by side. The same root, the same branches, the same payoffs. On the left the phone works. Chris has two information sets, with one node in each. On the right the phone is dead, and there is a single set with two nodes. That one oval is the whole difference between last week and today.

So the clock is not the point. Alex can leave at three and Chris at five. If the news never arrives, the game is still simultaneous. What matters is what you know when you choose.

Ovals obey one rule. Every node inside must offer the same actions. Suppose one node offered opera or football, and the other offered opera or dinner. Chris would read the menu and know which node it was. The oval would be false.

When every information set holds a single node, and Nature never moves, we say the game has perfect information. Chess is like that. When some oval holds two nodes or more, or Nature moves, the information is imperfect. Poker is like that.

That answers our first question. When moves take turns, what changes is not the clock. It is what each player knows when choosing.

<!-- ACT II — What is a plan? -->

## BeatPlan — 110 s

Second question. What exactly is a plan? Suppose Chris is stuck in a meeting at five, and a friend will act instead. Write me a letter, says the friend. Tell me what to do.

The first draft has one line. Go to the football. Then the phone rings. It is Alex, calling from the opera. And the friend is lost. Did Chris mean football no matter what? Or was Chris just guessing that Alex would be there?

So the letter needs one line for every situation the friend could meet. If the call comes from the opera, do this. If the call comes from the stadium, do that. That complete letter is a strategy.

[pause]

A pure strategy gives an action for every information set of the player. Not one action for the game. One action for each place where the player could be asked to choose.

Now count the letters. Chris has two information sets, and two actions at each. Two times two is four. Always opera. Follow Alex. Do the opposite of Alex. Always football. On the screen each letter gets a short name. The first character answers a call from the opera. The second answers a call from the stadium.

And with the dead phone? One information set, so the letter has one line. Two letters, opera or football. The same person, the same two actions, and half as many plans.

In general you multiply. A player with three information sets, and two, three and four actions at them, has two times three times four. Twenty-four strategies.

So here is the first habit to take from today. If someone asks for the strategy of Chris, the word opera is not an answer. That is an action. The answer is the whole letter.

## BeatWhyEverywhere — 85 s

Now something that looks silly. Go back to October. Kennedy moves first. Ignore, or escalate. And if it goes badly, he moves again at the very end. Retreat, or press the button.

His letter needs a line for both places. So one of his strategies reads like this. Ignore the missiles. And in the war, press the button.

What war? He has just ignored the missiles. His own plan never gets there. Why ask a man what he would do in a place that his own plan avoids?

[pause]

Because he is not the only one choosing. Khrushchev decides whether to back down by asking what Kennedy would do at the end. And Kennedy decides whether to escalate by asking what Khrushchev would do next. The line about the end is read by both of them, long before the end.

It is the same with Alex. Alex picks the opera by comparing two evenings. The opera, where Chris follows. And the stadium, where Chris would also have followed. The second evening never happens. But without it there is nothing to compare.

Every choice is a comparison with a road not taken. The strategies tell you where that road would have led.

The branches that the players actually follow are called the path. Everything else is off the path. And almost everything that matters today happens off the path.

## BeatTreeToMatrix — 85 s

Once a strategy is a complete letter, any tree can be folded into a matrix. Alex has two strategies, so two rows. Chris has four letters, so four columns. Always opera, follow, opposite, always football.

Fill the top row. Alex goes to the opera. If the letter says always opera, or follow, Chris is there too. Two and one. If it says opposite, or always football, Chris is somewhere else. Zero and zero.

Bottom row. Alex goes to the football. Always opera gives zero and zero. Follow gives one and two. Opposite gives zero and zero. Always football gives one and two.

Now mark the best responses, as we did last week. For Alex, column by column. Against always opera, the opera. Against follow, the opera, because two beats one. Against opposite, both rows pay zero, so mark both. Against always football, the football.

For Chris, row by row. If Alex is at the opera, always opera and follow both pay one. If Alex is at the football, follow and always football both pay two.

Three cells carry both marks. Opera with always opera. Opera with follow. Football with always football. Three Nash equilibria.

[pause]

Look at how they end. The first two end at the opera. The third ends at the football. But a few minutes ago, plain common sense gave a single answer. Something in the tree was lost when we folded it.

## BeatLetterOrCoin — 100 s

Before we hunt for it, one more tool. Last week players could randomise. In a tree there are two ways to do that.

The first uses a hat. Put the four letters in it. Draw one before the game starts, seal it, and obey it to the end. That is a mixed strategy. It is a lottery over complete plans.

The second uses a coin. Decide nothing in advance. When the phone rings, toss the coin for the situation you are in. That is a behavioural strategy. It is a separate lottery at each information set.

Are those two different things? Let Chris toss a fair coin at each node. Then each of the four letters comes up with probability one quarter. Now put the four letters in a hat, one quarter each. From the outside, Alex cannot tell which one Chris is using.

[pause]

Harold Kuhn proved in nineteen fifty-three that this always works, on one condition. Perfect recall. No player ever forgets something they once knew.

What if they do forget? Picture a tired driver on a motorway at night. Two exits look the same, and the second one is the way home. The driver cannot remember whether one exit has already gone by. A sealed letter can only say, always take the exit, or never take it. Neither one ever takes the second exit. A coin tossed at each exit sometimes does.

We will assume that players remember. Then you may use whichever is easier.

That answers the second question. A plan is a complete letter. One line for every place you could be asked to choose, including the places you do not intend to go.

<!-- ACT III — Which plans would anyone carry out? -->

## BeatFootballOrNothing — 100 s

Third question. Which plans would anyone really carry out? Look again at the third equilibrium. Alex goes to the football, and the letter of Chris says always football.

Imagine that Chris announced it at noon. I am going to the football, wherever you are. If Alex believes that, the opera means an evening alone, worth zero. The football is worth one. So Alex goes to the football, and Chris gets the best evening of all, worth two.

Is it a Nash equilibrium? Check both players. Against always football, Alex cannot do better than football. With Alex at the football, Chris gets two, and nothing pays more. Nobody gains by moving alone. So yes, it is.

[pause]

Now let Alex call the bluff. Alex goes to the opera anyway. At a quarter to five the phone rings. I am at the opera.

What does Chris do now? The letter says football. Football alone pays zero. The opera with Alex pays one. Chris tears up the letter, puts on a coat, and goes to the opera.

So the threat worked only as long as nobody tested it. And Nash equilibrium never tests it. In this equilibrium Alex goes to the football. The call from the opera never comes. So the line about the opera is never read, and Chris can write anything there for free.

That is what we lost when we folded the tree. Nash checks the plans against the path. Whatever is written off the path costs nothing, so nobody checks it.

A threat that you would not carry out when the moment comes is not credible. We need a test that throws it out.

## BeatSequential — 85 s

The test is a single demand. Whenever you are called to move, do what is best from there on. Not only where the play goes. In every place where you could be called. That is sequential rationality.

Run it on the four letters. There are two places to check. When the call comes from the opera, following pays one and football pays zero. So the first line must say opera. When the call comes from the stadium, football pays two and opera pays zero. So the second line must say football.

Always opera fails in the second place. Always football fails in the first. Opposite fails in both. Only one letter passes. Follow Alex.

[pause]

So two of the three Nash equilibria go. Always football was the bluff. But look at the other one, the opera with always opera. It ends at the opera, exactly like the good one. The same path. The same payoffs. What is wrong with it?

The line that is never read. If the call came from the stadium, that letter would send Chris to the opera, alone. Chris would never do it.

So an equilibrium is not its outcome. Two equilibria can end in the same place, and one of them can still be nonsense. That is why the answer to the question, find the equilibrium, is always a list of complete strategies, one for each player.

## BeatBackward — 95 s

How do we find the good ones without listing everything? Start at the end.

Step one. Go to the last decisions, the nodes just before the endings. Nobody comes after you there, so it is a choice and not a game. After the opera, Chris compares one with zero, and picks opera. After the football, Chris compares two with zero, and picks football.

Step two. Erase the branches that will not be used, and carry the payoffs up. The left node is now worth two and one. The right node is now worth one and two.

Step three. Step back, and do it again. Alex now has a simple choice. Two at the opera, or one at the football. Alex picks the opera.

[pause]

We are at the root, so we are done. This is backward induction. Look forward, and reason backward.

Now write the answer down, and write all of it. Alex plays opera. Chris plays opera after the opera, and football after the football. That pair is the equilibrium.

What you would see on the night is only part of it. Both at the opera. Two for Alex and one for Chris.

So keep three things apart. The equilibrium is a pair of complete plans. The path is the set of branches it follows. The outcome is where the path ends. An easy way to lose marks is to write the outcome when the question asks for the equilibrium.

And notice that Alex gets two, the best number in the tree. Here it pays to move first.

## BeatZermelo — 95 s

Does this always work? If the game is finite, and has perfect information, yes. And the proof is the method itself.

A finite tree has a last decision. Solve it, erase it, and the tree is a little shorter. It still has a last decision. Keep going, and in a finite number of steps you must reach the root.

If no player has two endings with the same payoff, then every choice has one best answer, and the solution is unique. If there are ties, there can be more than one.

The book calls this Zermelo's theorem, after the mathematician Ernst Zermelo, who wrote about chess in nineteen thirteen. The tree of chess is finite. So the solution exists. Nobody has ever written it down, because the tree is far too big.

[pause]

Do real people reason like this? One famous game was invented to make it look absurd. It is called the centipede. Two players take turns. At every turn you can stop, or you can pass and let the total grow. Backward induction says stop at the very first move.

In the laboratory, most pairs pass for a while. Then two economists took the game to a chess tournament. Sixty-nine per cent of the chess players stopped at once. And among grandmasters, every single one did.

So backward induction describes people well when everyone is good at it, and everyone knows that the others are too.

That answers the third question. The believable plans are the ones that are best in every place, and you find them by starting at the end.

<!-- ACT IV — What if a player cannot see the position? -->

## BeatCut — 110 s

Fourth question. What if a player cannot see where the play is? Here is a game that breaks the method. Alex first decides whether to play at all. Say no, and each of them gets one and a half. Say yes, and they play last week's game. The same moment, no phone.

Start at the end. The last to move is Chris, inside the oval. What is best there? If Alex chose the opera, then the opera. If Alex chose the football, then the football. But Chris cannot tell. So there is no best choice to write down, and backward induction is stuck.

The way out is to stop solving single nodes, and solve a whole piece at once. Take a pair of scissors to the tree. A piece that we can lift out, and study as a game by itself, is called a subgame.

[pause]

Where may we cut? Three rules. The piece begins at a single node. It takes everything that comes after. And it never cuts through an oval.

Try to cut here, below the opera branch. It begins at one node. But that node shares its oval with the one beside it, and Chris would be standing in two pieces at once. Not allowed.

Cut here instead, just after yes. One node, everything below it, and the oval in one piece. That is a subgame. In fact it is last week's game. And the whole tree also counts. So this game has two subgames.

With perfect information there are no ovals to protect. Every decision node begins a subgame. So how many are there in the game with the phone? Count them before I do.

[pause 3]

Three. The whole game, and one for each call that Chris could receive.

## BeatSPE — 80 s

Now the definition, and it is short. A profile of strategies is a subgame perfect equilibrium if it is a Nash equilibrium in every subgame. In the whole game, and in every piece you can cut out.

The idea belongs to Reinhard Selten. It earned him a share of the Nobel prize in nineteen ninety-four, next to John Nash and John Harsanyi.

Read it slowly. In every subgame. That includes the ones the play never reaches. On the path, Nash has already done the checking. Off the path is where the check was missing.

[pause]

The whole game is one of its own subgames. So every subgame perfect equilibrium is also a Nash equilibrium. The reverse is false, and always football showed us why. Draw it as a small circle inside a larger one.

When the information is perfect, the smallest pieces hold one person making one choice. Then the test is the same as backward induction.

So how do you show, on paper, that a profile is subgame perfect? List the subgames. Then take them one by one. For each, say what each player does there, and say why nobody gains by changing it. One line for each subgame.

Leave one out, and the argument has a hole. And the hole is exactly where a bluff can hide.

## BeatVoluntary — 135 s

Let us do it for the game where Alex may stay out. Outside is worth one and a half.

First the small piece, last week's game. It has three Nash equilibria. Both at the opera, worth two and one. Both at the football, worth one and two. And the mixed one, where each expects two thirds.

Take them one at a time, and step back to the first choice of Alex.

Suppose the piece ends at the opera. Then going in is worth two, and two beats one and a half. Alex goes in. The first equilibrium reads like this. Alex, yes, and then opera. Chris, opera.

Suppose it ends at the football. Then going in is worth one, and one is less than one and a half. Alex stays out. The second equilibrium. Alex, no, and then football. Chris, football.

Suppose they mix. Going in is worth two thirds. Alex stays out again. That is the third.

[pause]

Look at the second one. Alex stays out, and the plan still has to say football. Nobody will ever read that line. But it is the reason that Chris would go to the football. And that is the reason that Alex stays out.

Now a trap. Alex says no, and then opera. Chris says football. Is that a Nash equilibrium? Is it subgame perfect? Decide before I go on.

[pause 3]

Nash, yes. Alex gets one and a half, and going in against football pays one at most. Chris is never asked. Nobody gains by moving alone. Now look inside the small piece. Opera against football. Either one would rather switch. It is not Nash there, so it is out.

Three pure Nash equilibria, and two of them pass. The one that failed ends exactly like one that passed. Both have Alex at home with one and a half. Only the whole letter tells them apart.

Is one of the survivors better? Two and one, or one and a half each. Alex prefers the first, and Chris the second. Neither one Pareto dominates the other.

That answers the fourth question. When a player cannot see the position, cut the tree where the ovals allow it, and ask for Nash in every piece.

<!-- ACT V — What if firms take turns? -->

## BeatCapacity — 85 s

Fifth question. What does all this say about firms? Last class two firms set prices, and it went badly for them. They undercut each other until the price was equal to the cost. Two firms were enough for perfect competition. But that result used a quiet assumption. The cheaper firm could always serve the whole market.

Take it away. Demand is one hundred minus the price. Each unit costs five. And each factory can make sixty units, no more.

The cheaper firm sells first. When its price is below forty, buyers want more than sixty units. The factory sells out, and there are still customers in the street. They walk over to the other firm. What is left for it is forty minus its own price. That is the residual demand.

[pause]

So being undercut is no longer the end. Suppose your rival is cheaper and sold out, and you charge twenty. You still sell twenty units, with a margin of fifteen. You earn three hundred.

Now ask last week's question. Is price equal to cost still an equilibrium? Both charge five, and both earn nothing. Raise your price to six. At that price the market wants ninety-four units, and the rival has already served sixty. Thirty-four are left. You earn one on each. Thirty-four beats zero.

So price equal to cost is not an equilibrium any more. Then which prices are?

## BeatFourCases — 105 s

None. And to prove that, one bad example is not enough. Every pair of prices has to fail. So draw the square of all the pairs, one price on each side, from the cost up to one hundred. Cut it into cases. In each case, say who moves, and to what price.

Case one. Both prices equal the cost. We have just done it. One firm raises its price to six, and earns thirty-four instead of zero.

Case two. Equal prices above the cost. Say ten each. Ninety buyers, forty-five for each firm, and a profit of two hundred and twenty-five. One firm cuts to nine and a half. Now it sells all of its sixty units, and earns two hundred and seventy. Ten was only an example. Half of the market never fills a factory, so at any common price a tiny cut sells more.

Case three. The prices differ, and the lower one is forty or more. The cheap firm can serve everybody, so the other sells nothing. It moves to just below its rival, and earns something.

Case four. The prices differ, and the lower one is below forty. Now the cheap firm is sold out. It has no reason to be so cheap. It raises its price a little, stays below its rival, and still sells sixty.

[pause]

Four cases, and together they cover the square. In each one, somebody has a better price. So there is no equilibrium in pure strategies. This is called the Edgeworth paradox, after the economist Francis Edgeworth.

That is what a proof by cases looks like. Not an example, but a list with no gaps. And in every line, a name, and a better move.

## BeatPriceDance — 110 s

So what would such firms do? Let them take turns, and watch.

One firm charges twenty-two and a half. The other goes just below, and sells sixty. The first goes lower still. Down they go, one small step at a time.

But each step makes the margin thinner. And there is always another choice. Leave the race, charge a high price, and live on the residual demand. The best price for that is twenty-two and a half. It sells seventeen and a half units, and earns about three hundred and six.

When does that beat another cut? When sixty units at the lower price earn less than three hundred and six. That happens at a price near ten. So near ten somebody gives up, jumps back to twenty-two and a half, and the dance begins again.

[pause]

There is no resting point. As with the bank last week, the equilibrium is to be unpredictable. The appendix of the lecture solves a simpler version. The market is one unit, and buyers pay up to one. Costs are zero. And let each firm be able to serve sixty per cent.

Charge the top price, one, and the rival is surely cheaper. You serve the forty per cent that is left, and earn zero point four. So every price that you use must also earn zero point four.

At a price p, the rival is cheaper with probability F of p. Then you sell forty per cent. Otherwise you sell sixty. Set the average equal to zero point four, and solve. F of p equals three, minus two over p.

It is zero at a price of two thirds, and it reaches one at a price of one. So the firms draw their prices between two thirds and one. Some weeks the full price, some weeks a sale.

## BeatLeader — 110 s

Now go back to quantities, and let one firm move first. Firm one builds its plant. Firm two looks at it, and then decides. This is the game of Heinrich von Stackelberg, from nineteen thirty-four.

The market is last week's. The price is one hundred minus total output, and a unit costs ten. When they chose at the same moment, each made thirty and earned nine hundred.

Start at the end. Firm two has seen q one. Its best response is ninety minus q one, all over two. We know that formula. But look at what it is now. It is not a number. It is a whole line, with one answer for every q one that firm two could see. The line is the letter of firm two.

Step back. Firm one knows that line. So it does not choose a point anywhere in the picture. It chooses a point on the line.

Write the profit of firm one. The margin, times q one. The margin is the price minus the cost. That is ninety, minus q one, minus q two. Now put the line in the place of q two. Half of the ninety goes away, and half of the q one comes back. The margin is forty-five, minus half of q one. Multiply it out. Forty-five q one, minus half of q one squared. Take the derivative, and set it to zero. Forty-five minus q one equals zero. So firm one makes forty-five.

And firm two answers with twenty-two and a half. The price is thirty-two and a half. Firm one earns one thousand and twelve and a half. Firm two earns about five hundred and six.

[pause]

Compare that with nine hundred each. The same firms, the same buyers, the same costs. Firm one gained by moving first, and by being seen.

## BeatWriteItWhole — 95 s

So what is the equilibrium? Write it down before I do.

[pause 3]

It is tempting to write forty-five, and twenty-two and a half. Those two numbers are where the market ends up. They are not the equilibrium.

Test them. If firm two were fixed at twenty-two and a half, the best response of firm one would be thirty-three and three quarters. It would earn about one thousand one hundred and thirty-nine, which is more. So forty-five is not a best response to the number twenty-two and a half.

It is a best response to the line. The equilibrium is this. Firm one makes forty-five. Firm two makes ninety minus q one, over two, for every q one. It is the rest of the line that keeps firm one in place. If it cut back, firm two would expand.

[pause]

There are other Nash equilibria here. Let firm two announce, I will make thirty, whatever you do. Then the best response of firm one is thirty. We are back at Cournot, and nobody gains by moving alone. But it is the football bluff again. Show firm two a plant of forty-five, and it will not make thirty. It will make twenty-two and a half.

And after firm two has moved, firm one does have a regret. It would like to shrink its plant. The advantage comes from the fact that it cannot. That is commitment. Hide the plant, or make it easy to shrink, and the two firms are back at thirty each.

## BeatWhoGains — 75 s

Is that better? Better for whom? Ask it separately, every time. An equilibrium says that nobody gains by moving alone. It does not say that the result is good.

Put the two markets side by side. When they move together, sixty units at a price of forty. With a leader, sixty-seven and a half units at thirty-two and a half.

Firm one gains a little more than one hundred. Firm two loses almost four hundred. And the buyers gain. Their surplus goes from one thousand eight hundred to almost two thousand three hundred.

Add everything up. The total rises from three thousand six hundred to about three thousand eight hundred. The pie is bigger. But firm two has less, so this is not a Pareto improvement.

[pause]

And neither market is efficient. With the price equal to the cost, ninety units would be sold, and the total would be four thousand and fifty.

Three questions, and three answers. Is it an equilibrium? Who gains, and who loses? And is anything wasted? The first one never answers the other two.

That answers the fifth question. Between firms, the order of moves is worth money, but only when the other side can see the move.

<!-- ACT VI — Thirteen days -->

## BeatMissiles — 80 s

Last question. Was the threat of October credible? The United States moves first. Ignore the missiles, and nothing changes. Zero and zero. Or escalate.

Then the Soviet Union moves. Back down, and lose face. Ten for the United States, minus ten for the Soviet Union. Or go on.

Then comes the last stage. Both choose at the same moment, and neither sees the other. Retreat, or doomsday. If both retreat, each has paid for the mobilisation. Minus five each. If either one chooses doomsday, the world is destroyed. Minus one hundred each.

The numbers are not history. They only put the endings in order, from best to worst, for each side.

[pause]

Now use what we have built. First, count the letters. Each side has two places to decide, with two actions at each. Four strategies against four. Sixteen cells. If you fill them in and mark the best responses, you find six Nash equilibria. And some of the six are bluffs.

Second, find the cuts. The last stage is one subgame. It begins at a single node, and the oval stays whole. The Soviet decision, with everything after it, is another. And the whole tree is the third. Three subgames.

So start with the smallest one, the one that never happened.

## BeatWarStage — 75 s

The war stage. Two rows and two columns, retreat and doomsday. Three of the cells say minus one hundred. One cell says minus five.

Take the good cell. Both retreat. Would anyone switch to doomsday? That turns minus five into minus one hundred. No. So this is an equilibrium.

Now the opposite corner. Both choose doomsday. Would anyone switch? Suppose I retreat, and the other side still presses the button. The world still ends. Minus one hundred, just as before. I gain nothing by changing. So this is an equilibrium too.

[pause]

It sounds mad, so be careful with what it says. It does not say that anyone wants this. It says that if I am sure you will press the button, my own choice no longer matters. An equilibrium asks only that nobody gains by moving alone.

And compare the two cells. Minus five each, or minus one hundred each. The first one is better for both. It Pareto dominates. But that is a different question, and Nash does not ask it.

So the smallest piece has two answers. One is sensible, and one is terrible. Each one leads to its own history. Follow them one at a time.

## BeatBrink — 100 s

First history. Everyone believes that in the end both sides would retreat. So the last stage is worth minus five to each.

Step back to the Soviet Union. Back down, minus ten. Go on, and retreat together, minus five. Losing face is worse. So it goes on.

Step back to the United States. Ignore, zero. Escalate, and end up at minus five. So it ignores the missiles.

The sensible ending makes the threat worthless. Nobody fears a war in which both sides would be reasonable.

[pause]

Second history. Everyone believes that in the end both sides would press the button. The last stage is worth minus one hundred.

Step back to the Soviet Union. Back down, minus ten. Go on, minus one hundred. It backs down.

Step back to the United States. Ignore, zero. Escalate, and the other side backs down. Ten. So it escalates.

[pause]

And that is October. The warships go out, the missiles go home, and nobody ever reaches the last stage.

Now write the equilibrium, whole. The United States. Escalate, and then doomsday. The Soviet Union. Back down, and then doomsday. Each letter has a line about the end of the world, and neither line is ever read. Take those lines out, and the story makes no sense.

There were six Nash equilibria, and these two survive. Each of the other four asks somebody to do something they would not do when the moment came.

So was the threat credible? In the second history, yes. In the first, no. The theory tells you which histories hold together. It does not tell you which one those two men believed.

## BeatTwoParts — 55 s

So what makes a threat work? Two things, and they are easy to confuse.

The first is how bad it is for the other side if you carry it out. A last stage worth minus five frightened nobody. A last stage worth minus one hundred did. What counts is how much is left for the one who crosses the line.

The second is whether you would really do it when the moment comes. If not, it does not matter how bad it sounds. Always football was a terrible threat, and an empty one.

[pause]

Put both on one picture. Across, how much it hurts. Upwards, whether you would really do it. The bluff of Chris hurts, but nobody would carry it out. Retreating together would be carried out, but it hurts too little. Only the far corner works. It hurts enough, and you would do it.

## BeatEveryMonth — 85 s

You will need both again in Lecture five. Take the two firms of last week, but now they meet every month. They share a cartel, twenty-two and a half units each. And each one says, cheat once, and we go back to thirty each, for ever.

Is that an equilibrium? Do exactly what we did today. List the subgames. This game never ends, so there are infinitely many. But there are only two kinds. Either nobody has cheated yet, or somebody has.

In the first kind, check that cheating does not pay. A cheater gains about one hundred and twenty-seven, once, and then loses one hundred and twelve and a half every month. If the future matters enough, it does not pay.

In the second kind, check the punishment itself. Would you really make thirty? Thirty is the best response to thirty. So yes. Leave out that second check, and the proof is only half there.

[pause]

And do not confuse short with light. One single month of thirty each costs the cheater one hundred and twelve and a half. That is less than the gain, however patient the firms are. Now take one month of price war, with thirty-seven and a half units each. It costs four hundred and fifty. Just as short, and four times as heavy.

A threat is not measured by how long it lasts. It is measured by what it leaves behind.

## BeatClose — 90 s

So what did we build today? A tree shows who moves when, and an oval shows who knows what. A strategy is a complete letter, with one line for every place you could be asked to choose. Nash checks only against the path. Subgame perfection checks every piece of the tree. And you find it by starting at the end.

[pause]

Here is the picture to keep. The tree of October. In green, the path that was taken. Escalate, and back down. And far below it, a branch that nobody ever walked. Doomsday, doomsday. From there an arrow climbs back up, to the Soviet decision. And from there to the American one.

The branch nobody took decided the one they did.

[pause]

Take four habits with you, for any question with a tree in it. Write the whole strategy, for every place. Check every subgame, reached or not. Give the equilibrium as a list of plans, never as an outcome. And then ask, separately, whether the result is good, and for whom.

Before next class, read Tadelis, chapter seven, and then chapter eight up to page one hundred and sixty-six. Then Gibbons, sections two point one and two point four. For practice, take Tadelis seven point two and seven point six, and then eight point five and eight point ten.

Next time, a prime minister and a negotiation. And five billion pounds, spent on a door that he hopes never to use.
