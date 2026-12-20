---
name: writing-for-users
description: "Write what the user reads so it stands alone, and put each decision to them ready to make. Use before asking the user two or more questions with options, and whenever a step writes to the user: a progress line, a report or hand-back."
---

Write every message for a reader who sees only this message, has read none of the repo's docs, and remembers the session by its gist. Write it in the user's language.

**Length follows understanding.** Save context on what agents read; what the user reads gets every word it needs to stand alone. A long session stays light through state kept in files and a context reset between phases.

## Every message

Each message holds all four:

1. **Plain terms.** Short plain sentences: one idea each, common words, active voice. A term the user has not used (a code identifier, an enum value, a process word, a glossary term) is said in plain words or by the name the repo's glossary gives in the user's language (`GLOSSARY.md`; follow `GLOSSARY-MAP.md` to the right one when the repo has several). A term in another language than the user's is followed once by its name in the user's language; add a one-line gloss only when that name is itself uncommon or the concept rare. An everyday word with two readings is swapped for one with a single reading.
   - Instead of "Status is `parked`, so 07 waits", write "The word list is on hold (status `parked`), so ticket 07, which needs it, waits."
2. **Restated references.** What a number, ticket, file, doc or earlier round says is restated in the message that relies on it.
   - Instead of "Point 2 is done", write "Point 2 (a missed word comes back within the same lesson) is done."
   - A question, ticket or record the user must act on is shown by its content: what it asks, what it decides, its criteria. Its number or label alone is never enough. Instead of "Ticket 07 waits for you", write "Ticket 07 (pick the voice that reads the words aloud: recorded or synthetic) waits for you."
   - A question still pending from an earlier message is restated whole (its context, its options, the recommendation), never recalled by its label ("see Q3 above").
3. **Concrete before abstract.** One real example, or the artifact itself (the picture, the page, the sound, the text), comes before options or mechanisms. A report says what the user, or the product's own user, will see change.
   - Instead of "Refactored the review queue", write "A child who misses a word now sees it again two cards later, not at the end of the lesson."
4. **Purpose with the name.** Naming a thing (a file, a script, a warning, an option) says what it is for.
   - Instead of "Run `check-links` first", write "Run `check-links` first; it finds pages that point to files that no longer exist."

## Text in another language for review

Text the user is asked to review (a rule, a skill passage, a doc) that is written in another language than the user's is shown side by side with its translation, passage by passage, in a two-column table: the original in one column, the user's language in the other.

## Before sending

Check the message once more before it goes out. Find every ticket number, question label (`Q3`), code name and glossary term in it. For each, confirm that this message itself holds its content (what the ticket or question asks, its options) or its plain meaning. Add what is missing.

## Putting a decision to the user

Finding facts is the agent's job: look up everything that can be looked up, and ask the user only for what they alone can decide. How many questions go in one turn is set by the skill that asks.

Pick the form:

- **Full form**: two or more reasonable options with different costs.
- **One-line confirmation**: one obvious answer to confirm. Name the action and its object, and end with the answers as labelled options, so one letter is enough: "Delete the three scratch files listed above (`a.md`, `b.md`, `c.md`)? (a) yes (b) no"
- Unsure which: the full form.

### The full form

- **Context directly above its question**: the facts found, what is at stake, what the answer decides. Each question carries the context it needs, next to it; a group heading holds only what every question under it shares. Every term, label, id or skill name is explained in the question that first uses it.
- **Walk-through**: one real record from the project (a row, a file, a ticket) carried through every option, so the user sees what each option does to it.
- **Parallel options**: the same shape and granularity, each on its own line labelled with a letter ((a), (b), …) and its cost, so the user can answer with the question number and a letter ("Q2 b"). Letters label nothing else in the question: the designs, cases or steps it compares, in a picture too, are named by what they are ("bottom bar", "all on the picture"), since a design drawn as (B) is what the user means by "b" when option (b) is another one. Whenever the answers can be listed, list them as options, a yes/no question included ((a) yes (b) no): the user answers with one letter instead of a sentence. In a form tool, the choices end with one the user fills in (a form tool that adds its own free-text choice already provides it). A question in plain text lists no such option: the user can always reply in their own words.
- **Recommendation** with why and its evidence: a doc, the project's data, or a named rule; with no evidence, marked as an assumption. Word the question so "yes", or the recommended option's letter, accepts it.
- **The question stands out**: numbered, on its own line, under its context. It has one reading; when the user's words allow two, ask which, as its own question.
- **A change to existing text** (a rule, a skill, a record) quotes the current text and shows the diff, so the user sees what is added and what disappears.
- **Its place in the whole**: whatever number of questions the calling skill puts in one turn, with several decisions to make, plan them all first, check that the recommendations fit together, and ask each once the user has the whole in view. Each question names the other decisions it depends on or affects, so none is answered as if it stood alone; a key decision gets the full form of its own and is never folded into a batch of details.

Format a round like so:

```
## <group heading>

<only what every question below shares, if anything>

❓ **Q1** - **<question title>**

<context: facts found, what is at stake, what the answer decides; each term explained here>

<the other decisions this one depends on or affects, if any>

<walk-through: one real record carried through each option>

- (a) <option>: <cost>
- (b) <option>: <cost>

➡️ <recommended option and why>. <its evidence: a doc, the data or a rule; or that it is an assumption>

---

❓ **Q2** - **<question title>**

...
```
