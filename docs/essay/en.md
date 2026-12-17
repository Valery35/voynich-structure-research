# We deciphered the Voynich manuscript. No need to read it.

*600 years of debugging*

[Valery35](https://github.com/Valery35/voynich-structure-research/blob/main/AUTHORS.md) · With AI assistance from Astra 6.3 · An essay based on [the ASTRA research report](https://astra-voynich.burblingblock8.chatgpt.site/report.html)

I’ve been reading other people’s code since the days of punched cards. When somebody tells me that nobody has managed to read the documentation in six hundred years, my first question is whether the client ever tried.

With the Voynich manuscript we ran into an early difficulty. We couldn’t find the client.

We did find a volunteer willing to read anything we put in front of it, in any language, including several as yet unknown to science. That was how artificial intelligence joined the project.

Let me spoil our chances of making the evening news. Astra and I haven’t translated a single line. I took a liberty with the headline. We wanted to work out how people could have made a book like this and where things might have gone wrong. For that I can live quite happily without knowing what they thought of the medicinal properties of mint.

I have my doubts about the mint, too.

<!--download-->
[Русский](ru.md) · [Download the essay, exam and printable slips](https://github.com/Valery35/voynich-structure-research/raw/refs/heads/main/docs/essay/ASTRA-exam.zip)
<!--/download-->

## Where did he put the intermediate result?

At first Astra and I tried out alphabets, built matrices and looked for switches between states. On a computer it takes a second to lay the text out in columns, shuffle them, regroup the letters and read diagonally. If nothing comes of it, the original file is right where you left it.

Where did the scribe leave his?

**That was when we moved the problem from our computer to his desk.** Picture an open book, a sheet of parchment, a quill and an inkwell. It’s the fifteenth century. From now on, for every operation we asked the scribe to perform, we wanted to know what he’d be doing when he ran out of room on the line.

The Getty Museum shows how parchment was prepared, a page ruled and a quill cut. Even the angle of the cut affected the appearance of the script. And here we were, hoping to extract an extra bit of information from the way two strokes joined.

Suppose the cipher calls for copying out all the words of one length, then those of another, then putting them back in order. A medieval scribe was perfectly clever enough to do it. I wanted to know what he was getting paid. How did he mark the words he’d done? How did he find his place again? How many times did he have to copy the same page?

Let’s try a cheaper version. The last mark he made is still in plain sight. Let it tell him how many letters to take next from the original. He glances at the mark, consults his table and writes the next group. The machine’s memory consists of the last few millimetres of parchment, already paid for.

In stage 145 we worked out which operations a scribe could perform in one pass even when our analysis took three. In stage 147 we sat a simulated scribe down at the desk and handed him Dante. We felt reasonably confident about Dante. His text was known to mean something.

In one model, a final `d` told the scribe to take one letter from the original, an `o` meant two, and most other endings meant three. He assembled the new entry from pieces in a table and started afresh on each line. We wrote these instructions for the experiment. No such document has turned up among Dante’s papers.

How many distinct forms would we see as we sampled more entries? Here are the expected counts, rounded to the nearest whole number.

| Sample | Dante through our table | Hand 3, Currier B, ZL transcription |
|---|---:|---:|
| 500 entries | 344 | 346 |
| 1,500 entries | 700 | 805 |

Had the client agreed to inspect the first five hundred entries, I’d have sent the invoice. By fifteen hundred our scribe was repeating himself far too often. None of the models reproduced the variety of all three hands we tested at both scales.

We did have something we could put into another person’s hands. A set of instructions. Ever since, my favourite question for anyone with a theory about the Voynich manuscript has been this.

**Here’s a quill. Show me the second line.**

## On recruitment

*Bologna, 1423. A scene from an imaginary workshop.*

“We need literate, diligent men with the patience to sit still and the discretion to keep a secret.”<br>
“Men like that cost money, sir.”<br>
“What have you got among the hungry?”

Bartolomeo gave it some thought.

“Among the hungry, sir, we have a considerably wider choice.”

The advertisement promised room and board, training at the firm’s expense and opportunities for advancement.

They slept in the workshop. They ate there too. They learnt from their own mistakes.

An opportunity for advancement arose whenever the senior scribe died.

**We write for food. Since 1423.**

There’s a question about the budget in here somewhere. Suppose Bartolomeo can hire one more apprentice for a bowl of soup. What would a second lot of parchment cost him? Which of the five gets paid for a day spent checking somebody else’s work? And if the client pays by the finished leaf, how many volunteers will there be to start one over?

Naturally, we don’t have this workshop’s accounts. But whenever I find myself reaching for a mathematical explanation of some oddity in the text, I now try a little bookkeeping first.

## Five scribes sit an exam

Lisa Fagin Davis’s palaeographic analysis distinguishes five hands in the manuscript. Here’s how we imagined the five men’s first day on the job.

A physician brings a table to a workshop. The master calls his five scribes together.

“What’s two and two?”<br>
“Four.”<br>
“Write it down using the table.”

An hour later there are five wax tablets on the desk. All five inscriptions are different. The master, an old hand at this, shuffles the tablets and deals them out again.

“Read.”<br>
“Four!”

The work passes inspection. Brother Matteo rubs the question off the board.

“By vespers,” says the master. “Anyone who falls short goes out to the country to work as a village clerk.”

That morning the five of them had shared a heel of bread. The fifth ate his share at once so he wouldn’t have to think about food again until evening. It worked for a little while.

The whole family had put up the money for his training. It took everything they had. When his father first brought him to town, the two of them stood outside the workshop door for a long time. His father told him to wipe his feet. He did. They stood a little longer. His father told him to wipe his feet again.

Now he writes his own letters home. The village priest reads them aloud to his mother. She always asks him to read her the bit about how well they feed him just once more.

The fifth has already claimed the window seat. He has to make the fair copy. He gets whatever daylight the other four leave him.

### The scribes’ qualifying examination. Bologna, 1423

Brother Matteo hands out the slips. Each man sees only his own instructions. Try taking each of the five men’s places in turn.

**We invented this table for the experiment.** Write the plant first, immediately followed by the number of leaves. Leave no gap inside an entry. Put a space between entries.

| Plant | Sign | Leaves | Sign |
|---|---|---:|---|
| Mint | `m` | I | `n` |
| Sage | `mi` | II | `in` |
| | | III | `iin` |

<!--exam-->

**1.** First scribe. Write down two mint leaves.

**2.** Second scribe. Write down one sage leaf.

**3.** Third scribe. Write down three mint leaves.

**4.** Fourth scribe. Write down two sage leaves.

**5.** Fifth scribe. Make a fair copy of the four tablets in order. Keep every entry.

<details><summary>Check the work</summary>

**1.** Mint gives m and two leaves give in. The tablet reads min.

**2.** Sage gives mi and one leaf gives n. The tablet reads min.

**3.** Mint gives m and three leaves give iin. The result is miin.

**4.** Sage gives mi and two leaves give in. The result is miin.

**5.** The tablets were in the order of the assignments. The fifth scribe kept both repetitions.

</details>

<!--/exam-->

By evening the fifth man’s eyes are watering. He holds the first tablet up to the window. Then the second. He swaps them over. His elbow catches the inkwell. He catches it just in time.

“Matteo, give me a light. I must have missed a stroke.”

Matteo holds the candle. They check again. Everything agrees.

In a neat hand the parchment reads `min min miin miin`.

**Four different orders. Two pairs of identical entries. Five faultless scribes.**

Six hundred years later I come along, open my database and set about finding out why the lazy fellow copied the same thing twice.

For all I know, he was the only one of us who thought to check.

In our little experiment the boundary between the plant and the quantity existed for as long as it took a scribe’s eye to travel from one column of the table to the other. It never reached the parchment. The first man wrote `m + in`, the second `mi + n`. The more faithfully they followed the instructions, the more reliably the distinction disappeared.

Now divide up the work. The physician has supplied one table, in a physician’s handwriting. To save five men crowding round one desk, somebody makes two copies. In one, a hairline stroke gets taken for part of a character. Two scribes share that copy. A week later we find a hundred identical departures from the original in their work and publish a paper on two schools of cryptography. One man’s pen slipped once.

It could have happened. We have yet to find a single such table. We do know how one questionable instruction produced dozens of immaculate matches right before our eyes.

## How we scored a hundred per cent

On the back of leaf 17 we picked out entries with a distinctive ending. In a conventional Latin transcription they look like `dain` and `daiin`. You can count the `i` marks between the `a` and the `n`. So far that’s all the arithmetic I’ll vouch for.

We compared entries on different lines in the same paragraph. Would the number of `i` marks agree when the words to the left were different? **Eighty-two matches out of eighty-two.**

Years of working with databases have taught me to fear results like that. First find out who didn’t get into the sample.

The ZL transcription had sixteen entries of the right shape. Fourteen had two `i` marks apiece. Two had one. Here are both troublemakers, with their addresses.

| Line | Entry | Left neighbour |
|---|---|---|
| 17 | `qoain` | Start of line |
| 19 | `dain` | Start of line |

We’d required a word on the left.

<!--switch-->

The fourteen surviving entries supplied all eighty-two pairs, with the same entries doing duty over and over. Let the beginning of a line count as a neighbour and we get **82 out of 107**. On this leaf, shuffling while preserving line position already predicted all 82 matches in the original sample.

I count [the post-mortem in stage 261](https://astra-voynich.burblingblock8.chatgpt.site/report.html#selection) among our most useful results. We’d set out to show how five people could faithfully carry out one bad instruction. Two of us proved quite sufficient.

## We did manage to read something

Avicenna.

In Book II of The Canon of Medicine, remedies are described in terms of heat, cold, dryness and moisture, among other properties. Each property can have its own degree. For an experiment this is a luxury. We have the original and can damage it to our exact specifications.

Take an invented example, “hot in the first degree, dry in the second”. Imagine the designer of the table assigned the same sign to the first and second degrees. The scribe follows instructions to the letter. The reader sees two identical marks. Whose pay do we dock?

[We selected 184 formulas](https://astra-voynich.burblingblock8.chatgpt.site/report.html#canon). Of these, 69 specified both degrees separately. In 67 pairs the degrees differed. After merging I and II, 25 of the 69 pairs remained distinguishable, or **36.2%**. In comparable passages of the Voynich manuscript, two transcriptions gave **35.3% and 37.6%**.

Lovely. Particularly if you forget that we tried several ways of damaging Avicenna before settling on this one. The frequencies of individual patterns didn’t match up. And both transcriptions were made from the same book. We had no spare Voynich manuscript.

We tried reading a passage anyway. After a search over 1,048,320 keys per transcription, one of the best tables offered a tempting reading for `chedy qokeey odaiin` on leaf 81r. “Hot and dry, I or II.” We’d supplied the meanings “hot” and “dry” ourselves. On the test leaves we got three matches in 972 passages in one version and three in 1,346 in the other. With separate degrees we got none.

I wouldn’t take that prescription to a chemist.

## What if the workshop did a perfectly good job?

Several researchers have managed to explain aspects of the book without any help from our physician.

Marcelo Montemurro and Damián Zanette found long-range patterns in word distribution consistent with meaningful text. Sterneck, Polish and Bowern grouped pages by their text. The groups corresponded closely to a combination of scribal hand and illustrated subject. That gives us good reason to take a connection between the writing and the pictures seriously.

Torsten Timm explored how similar words could arise when a scribe copies nearby writing with small changes. In our own simulations, forbidding certain repetitions was enough to reproduce one feature we’d hoped would identify a meaningful source.

What if each scribe had his own way of interpreting the same instructions? When we gave each hand its own adjustment, accuracy on the test data fell in both transcriptions. On the evidence before us, I can’t recommend disciplinary action against any of the five.

## Who was teaching whom?

In handing out the exam slips I’d overlooked a small detail. We’d put the scribe at the school desk. An apprentice apothecary might have been sitting there too.

**Our general hypothesis is that several scribes working together in the first half of the fifteenth century produced an illustrated reference work or teaching manual using an imperfect system of encoding.** If two different orders came out identical, as they did in our exam, the finished book alone could never tell us which order was right.

Picture a page with five nearly identical entries for mint. In one workshop a physician is showing a pupil how changing the amount of mint affects a preparation. In another the master has told an apprentice to write the same thing five times until he learns where to leave a gap. And if the workshop took an order for an apothecaries’ manual, there could be apprentices on both sides of the counter.

We even tried a problem about sparrows. Six on a branch, three more arrive, nine in all. In our Russian example the program picked out the numbers and the word for sparrows. In eleven genuine fifteenth-century problems it found two matches. Both times it mistook grammatical words for numbers.

In the manuscript itself the strict pattern turned up in three of 335 test paragraphs in ZL. Shuffling words within paragraphs gave us about five on average. We couldn’t establish an arithmetic key or identify one of the five scribes as the instructor.

Both possibilities remain open. What I like is the question they leave us with.

**We’re trying to decipher a medieval document whose makers may still have been learning how to write it.**

## Hanlon’s razor, as adapted by ASTRA

My guess is simple. This is an ordinary working document of its time. I would start with what people knew in the fifteenth and sixteenth centuries and what they could do with pen and ink.

I left extraterrestrials off the workshop payroll. So far we have managed to fill every vacancy locally.

I would hang Hanlon’s razor above the scribe’s desk. We wrote our own inscription for the workshop.

**Never credit a master cryptographer with what an apprentice scribe could manage by mistake.**

Suppose two scribes add an extra stroke in exactly the same place. You say it switches the cipher. I say they shared a badly copied table.

I do, of course, have one considerable advantage. I’ve already worked out what to call the owner of the workshop.

So let’s turn the page. First, though, let’s each write down where we expect that stroke to appear on the next page and where it should be absent. If I pull another hungry apprentice out of my sleeve every time I get it wrong, please count him as an extra parameter in my model.

## Signing off on the manuscript

Then I remembered how we sign off on software projects, and the five different hands suddenly made perfect sense.

- The first scribe was a developer.
- The second was a developer who’d read the specification differently.
- The third was an intern.
- The fourth was an information security officer.
- The fifth was an information security officer assigned to keep an eye on the fourth.

There was no room in the budget for a tester.

*From the imaginary minutes of the acceptance meeting. Bologna, 1423.*

“Can you read it?”<br>
“No, sir.”<br>
“Could an outsider?”<br>
“Even less chance, sir.”<br>
“Security requirements met. Sign here.”

“Where?”

*The fourth scribe silently points to the spot. The fifth checks where he pointed.*

**Confidentiality guaranteed for six hundred years. We’ve had a few difficulties with availability.**

## Who bought the result?

More than a century and a half after the book was probably made, the accounts department enters the story. At last, a familiar literary genre.

A letter from Jan Marek Marci preserves a report that Rudolf II gave the person who brought him the manuscript 600 ducats. Stefan Guzy traced a transaction in 1599. Karl Widemann, a physician, sold the emperor a collection of books for 600 Rhenish gulden. A shipping record mentions a small barrel of curious books.

I’d dearly love to sit the emperor down opposite the dealer.

“Sir, this book is impossible to read!”<br>
“Precisely why, Your Imperial Majesty, it costs six hundred ducats.”

On stage, a pointing finger identifies the book. We’ve yet to find the equivalent of that gesture in the archives. The currencies differ, the price covers the entire collection and our book has yet to be placed inside the barrel.

## What can we read while we wait for the dictionary?

Suppose I bring you a book and ask you to put the spaces back. I forgot the dictionary, but I did leave you a few pages with the answers.

Using examples from other sheets, we restored 25,864 of 29,166 spaces. We also supplied 2,648 extras. An examiner marking each space separately might be impressed. Insist on a perfect copy of an entire passage of twenty signs or more and only 29.1% pass.

It works the other way round, too. Show us a space and we can sometimes guess the missing character more accurately. So far we have learnt to agree with the person who transcribed the manuscript into modern notation.

I had another question. If a scribe has just chosen one of two endings, is that choice worth remembering? Applying the second hand’s rule to the third hand’s work gave us 1,608 correct answers instead of 1,478 in one transcription. We swapped their roles and got 1,832 instead of 1,945. The other transcription showed the same reversal. I would hesitate to appoint a teacher on the strength of those marks.

### Where to look next

A figure on a zodiac wheel has the label `otaiin otain`. The same two words turn up in the same order in the work of two other hands. If I were indexing the book, I would already have four references for one entry. I still have no idea what to put under “Subject”.

We made a catalogue of 30 labels. Quire 20 yielded 28 of them. Yet none of 18 single-word vessel labels appeared in exactly the same form in the 248 paragraphs we checked there. It is remarkably easy to mistake a good index for a dictionary.

Two successive lines on f96r send us to the same leaf. For `qokeol okol` go to the back of f100. For `chol cholody` turn it over again. We can check both matches without a translation. Whether the author wanted us to turn that leaf is another question.

Three paragraphs on f112v begin with `pcho`. Each opening line contains `olkeedy`. I was ready to use this as a way to locate entries. Outside that sheet it never worked once.

### Where the six digits came from

On f106r we get the same sequence twice.

**3 3 3 2 2 2**

A good moment to ask who put the numbers there. We did. We kept words with four particular endings and replaced the endings with indices. Some words disappeared in the process. What we can point to is the reversal of the next two fields after `qokaiin` in the two sequences.

On f80r and f103v we could leave every word in place.

|Folio|First five tokens|
|---|---|
|f80r.45|okain shedy **qokan** chedy **qotain**|
|f103v.25|sain olkeeey **qokan** oteedy **qotain**|

We hid the known ending of the last word in the second line. Four examples from another hand suggested `qotain`. All four came from one sheet. Going the other way gave us a one-all draw. Insist on an exact `qokan` on the left and we run out of examples altogether.

In 19 of Avicenna’s 20 explicit descriptions of cold and dry remedies, the second grade was higher. That looked promising. But among 42 transitions from the first grade to the second, 22 remedies were hot and dry and only 18 cold and dry. Shuffling the manuscript markers usually gave us a table of qualities at least as convincing as our own.

One more thing emerged when we simulated three copies of a set of instructions. With nearly the same fraction of altered symbols, we identified the original scheme in both samples about 95 times out of a hundred with random slips and 53 times with a systematic substitution. That is why a single table takes up so much room in this story. We have yet to find the table itself.

[Check the lines, tests and counterexamples](https://astra-voynich.burblingblock8.chatgpt.site/report.html#findings)

## So why bother?

Give someone who works with geographic information systems two old maps. Cover up the place names. They can still check where the road crosses the river, which bank the village stands on and whether somebody copying the map has moved the bridge half a kilometre downstream.

That’s the sense in which I don’t need to read the manuscript. I want to find the bridge.

On leaf 76r, lines 53 and 55, we find `saiin` and `sain`. We can record the addresses, the shared part, the one-mark difference and the neighbours. If we’ve understood how an entry works, where else should a pair like that turn up? So far, matching the distance between lines has made the excess of repeated stems with different counts disappear in the test sample. We’ve reused test leaves, too. The next convincing trial will need a prediction written down in advance and fresh material set aside to test it.

Our first report covered 264 stages. The journal now reaches stage 421. We caught ourselves out in one of them. I doubt we caught ourselves every time we should have.

If somebody really does read the manuscript tomorrow and it says “take two leaves of mint”, I’ll be delighted. Particularly if there’s a note in the margin in another hand.

*“I asked for three.”*

---

[Sources and tests in the research report](https://astra-voynich.burblingblock8.chatgpt.site/report.html#sources)
