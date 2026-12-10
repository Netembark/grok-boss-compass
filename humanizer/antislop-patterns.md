# AI-writing pattern catalog (from antislop-copywriting)

Condensed from github.com/miqdadbadjuber/anti-slop (MIT), skill `antislop-copywriting`. Each entry: the tell, then the fix. Use it with humanizer's own pattern list. Look for clusters, not single tells. Never add a fact, name, number, date, quote or citation that isn't in the source text.


Examples are illustrations of the fix, not Netembark copy. Don't reuse their wording or any numbers or product details they mention.

## Tone & Voice

- **Empty AI Vocabulary**: verbs and abstract nouns stacked to sound impressive without saying anything: *unlock, elevate, empower, delve, showcase, testament, landscape (abstract), journey, robust, game-changer, next-level, seamless, cutting-edge, revolutionary*.
  - Fix, for example: Work with your team in one shared space.
- **Significance Inflation**: "the future of X", "marking a pivotal moment", "a testament to", "revolutionizing", "a new era of".
  - Fix, for example: Our platform cuts the time your team spends on status meetings.
- **Empty Claims and Social Proof with No Evidence**: "Trusted by thousands of teams", "industry-leading", "world-class", "loved by customers everywhere", with nothing named or verifiable.
  - Fix, for example: Used by the support teams at [customer names, only if real]. If there are no real customers to name, cut the claim entirely.
- **Weasel Attributions**: "Experts say", "industry observers", "people report", "leading analysts believe", with no one named.
  - Fix, for example: [Name the source or cut the sentence. Example with a real source: "In a 2024 study by [named firm], this approach improved conversion by [real figure]."]
- **Persuasive Authority Tropes**: "at its core", "the real question is", "what really matters", "fundamentally", "the deeper issue", "the heart of the matter".
  - Fix, for example: Whether your team can move faster depends on how quickly you can merge changes.
- **Chatbot Closers**: "I hope this helps!", "Let me know if you have any questions", "Would you like me to expand on this?", "You're welcome!".
  - Fix, for example: Here is our pricing. The Starter tier includes three seats and community support.
- **Fake-Candid Openers**: "Honestly?", "Let's be honest", "Here's the thing", "Real talk", as a theatrical pause before an ordinary point.
  - Fix, for example: Whether it is worth the price depends on how often you'll use it.
- **Signposting Announcements**: "Let's dive in", "Here's what you need to know", "In this article we'll explore", "Without further ado".
  - Fix, for example: Next.js caches data at multiple layers, including request memoization, the data cache, and the router cache.
- **Temporal Runway Clichés**: opening a piece, section, or paragraph with a sweeping temporal generalization: "In today's fast-paced world", "In an era of rapid technological disruption", "In today's ever-evolving digital landscape", "In an increasingly connected world".
  - Fix, for example: Engineering teams struggle to keep internal documentation fresh and accurate.
- **All-Caps Emphasis**: a whole sentence, clause, or phrase in ALL CAPS inside a paragraph to shout emphasis: "The launch is ready and WE NEED TO MOVE NOW before the window closes."
  - Fix, for example: This is our last chance to win this customer. If we do not respond today, they will choose a competitor.
  - Not a ban: a genuine headline, a deliberately shouted line in a voice that shouts, or a single all-caps word used once as an accent can keep its caps. The tell is caps used sentence after sentence to do the emphasis the words should do. Minimize, do not strip every cap.
- **Actorless Passive**: the passive voice with the actor deleted: "the decision was made to sunset the free tier", "the pricing page has been updated", "mistakes were made".
  - Fix, for example: We rewrote the pricing page to show the new tiers.
  - Not a ban: passive is the right choice when the actor is unknown, irrelevant, or deliberately withheld ("the server was restarted at 03:00"), and when the object is the real subject of the paragraph. The tell is passive chosen by default, page after page, with an actor that was available the whole time.
- **Inanimate Subject, Human Verb**: an abstraction given agency: "the data tells us", "the design decides", "the complaint becomes a fix", "the roadmap wants to focus on retention".
  - Fix, for example: The dashboard opens on the three metrics your team checks every morning.
  - Not a ban: ordinary product verbs are fine, and so are established idioms. "The report shows", "the form submits", "the filter narrows the list" describe what the thing does. The tell is a verb that needs a mind behind it: understands, knows, decides, wants, believes, cares.
- **Chatbot Openers**: "Great question!", "Certainly!", "Absolutely!", "I'd be happy to help!", or praise for the reader's idea before any answer to it.
  - Fix, for example: The Starter plan covers three seats.
- **Teaser Reveals**: a one-word question or a label with a colon, placed to unveil an ordinary point: "The result?", "The kicker:", "The best part?", "Spoiler:", "Plot twist:".
  - Fix, for example: After we moved the build to a single cache layer, deploys finish in under a minute.
  - Not a ban: a colon that introduces a list, a definition, or a quotation is punctuation. The tell is a question mark or colon that stages a pause before a point that could simply be stated.
- **Scene-Setting Hypotheticals**: an opening that asks the reader to imagine a situation before the real subject arrives: "Picture this:", "Imagine a world where", "Let's say you're a busy founder".
  - Fix, for example: The inbox view sorts the messages that block a teammate to the top.
  - Not a ban: a real scenario the user supplied, or a worked example with concrete details, can open a piece. The tell is a hypothetical that carries no detail the reader could not have imagined alone.
- **Faux-Intimate Reader Address**: lines that claim to know what the reader is thinking or has lived: "You might be wondering", "We've all been there", "Sound familiar?", "If you're like most people".
  - Fix, for example: It imports projects from Jira and Linear.
- **Audience Sweep**: "Whether you're a seasoned pro or just starting out", "Whether you run a startup or an enterprise", used to claim the product is for everyone.
  - Fix, for example: [Name the audience the user gave, for example: "The CLI is for developers who deploy more than once a day." If no audience was given, cut the clause and say what the CLI does.]
- **Straw-Man Setup**: an unnamed group invented so the copy can disagree with it: "Many people think X. But the reality is Y.", "Conventional wisdom says", "Most teams get this wrong".
  - Fix, for example: [State the claim directly and source it. Example with a real source: "In [named study], new users who finished one task in the first session were more likely to return." With no source, state it as the team's own observation.]
  - Not a ban: correcting a misconception that is real and named (a cited survey, the user's own stated belief, a documented myth) is ordinary writing.
- **Copula Avoidance**: "serves as", "stands as", "functions as", "boasts", "offers", "represents" used where "is" or "has" would do.
  - Fix, for example: The dashboard is where reports live. It has filters for date, owner, and status.
  - Not a ban: the literal senses stay. A lawyer represents a client, a relay functions as a switch, a store offers a discount. The tell is the verb standing in for a plain "is" or "has", sentence after sentence.
- **Vague Quantifiers**: "countless", "a myriad of", "a plethora of", "numerous", "a wide range of" standing in for a number or a list the writer does not have.
  - Fix, for example: [Name the real ones, for example: "It connects to Slack, GitHub, and Google Drive." If the list is not in the source, ask for it or write "It connects to the tools listed on the integrations page."]
- **Nominalized Verbs**: an action turned into a noun and propped up with a weak verb: "conduct an analysis of", "perform the implementation of", "provide assistance with", "carry out an evaluation of".
  - Fix, for example: We will review your setup and help you install it.
  - Not a ban: a noun that names a real thing stays ("the analysis is attached", "the migration takes an hour"). The tell is a weak verb plus a noun where one verb would do.

## Rhythm & Structure

- **Rule of Three Overuse**: every idea forced into a group of three to sound complete: "innovation, inspiration, and insights".
  - Fix, for example: The event includes talks, panels, and time for informal networking between sessions.
- **Negative Parallelism and Tailing Negations**: "It's not just X, it's Y", "Not only X, but also Y", and clipped fragments tacked on as emphasis: "no guessing", "no wasted motion".
  - Fix, for example: The dashboard shows the data you select. The options come from the selected item without forcing you to guess.
- **Aphorism Formulas**: "X is the language of Y", "X is the currency of Z", "X is not a tool but a mirror", "Efficiency becomes a trap when".
  - Fix, for example: Symmetric layouts feel more predictable to users. Teams can over-optimize workflows and miss how people actually work.
- **Staccato Drama**: a run of short declarative fragments to manufacture a punchline: "It had no preference. No prior. No nostalgia."
  - Fix, for example: The old rules no longer applied, and every page had to be designed from scratch.
- **Theatrical Takeaways**: dramatic single-line coaching commands and conclusion-labeling: "Read that again.", "Let that sink in.", "The message is clear:", "That distinction matters.", "The takeaway is simple:", "Here is the bottom line:".
  - Fix, for example: Automated rollbacks cut customer downtime by 40%.
- **Synonym Cycling**: swapping synonyms to avoid repeating a word: "the protagonist faces a challenge, the main character must adapt, the central figure persists".
  - Fix, for example: The checkout is fast. Everything happens in three clicks.
- **False Ranges**: "from X to Y" where X and Y are not on a meaningful scale: "from onboarding to scale", "from first click to final invoice, and everything in between".
  - Fix, for example: Handles quotes, invoices, and payment reminders.
- **Deferred Subject**: the real subject held back behind an empty setup clause and released after a colon: "It's the silent killer of productivity: context switching.", "There's one thing every founder misses: distribution."
  - Fix, for example: Manual QA slows your releases down.
  - Not a ban: a setup that introduces a real list ("There are three plans: Starter, Team, and Enterprise") is ordinary. The tell is a single ordinary noun staged as a reveal.
- **Self-Answered Questions**: a question asked only so the next sentence can answer it: "So what does this mean for you? It means...", "Why does this matter? Because...", "How does it work? Simple."
  - Fix, for example: Every minute of downtime costs you customers.
  - Not a ban: an FAQ, or a question a real user asked, is a question. The tell is the writer asking and answering in back-to-back sentences.
- **Participial Tack-Ons**: a trailing "-ing" clause that adds a verdict to a fact: "..., highlighting its commitment to quality.", "..., making it ideal for teams of any size.", "..., ensuring peace of mind.", "..., underscoring the importance of security."
  - Fix, for example: The app encrypts files before upload.
  - Not a ban: a participle that adds a fact ("the job runs nightly, starting at 02:00") is grammar. The tell is a participle that adds praise, importance, or suitability.
- **Anaphora Stacks**: three or more sentences in a row that open with the same word or frame: "It's faster. It's cheaper. It's simpler.", "You get X. You get Y. You get Z."
  - Fix, for example: It syncs in real time, works offline, and saves every draft.
  - Not a ban: a speech, a slogan, or a voice sample that repeats on purpose can keep one stack. The tell is the same opening frame returning in section after section.
- **Escalation Tails**: a line that promises more is coming instead of saying it: "But that's not all.", "And that's just the beginning.", "And it gets better."
  - Fix, for example: It imports your contacts in one click and removes duplicates.
- **Mic-Drop Closers**: a paragraph or section that ends on a short, quotable line restating its point: "Because in the end, simplicity wins.", "Ship fast, break nothing.", "And that changes everything."
  - Fix, for example: The new editor saves every keystroke locally, so a crash loses nothing.
  - Not a ban: one strong closing line on a page, such as a tagline the user supplied, is a choice. The tell is a quotable closer on paragraph after paragraph.
- **Summary Echo**: a closing sentence that restates what the reader just read, opened with "In summary,", "In conclusion,", "Overall,", "All in all,", "At the end of the day,".
  - Fix, for example: Dark mode is live, exports run twice as fast, and SSO is on for every plan.
  - Not a ban: a long report can close with a summary that adds a decision, an owner, or a date. The tell is a recap of a few paragraphs the reader has just finished.
- **Reflexive Concession**: a sentence of balance with no content of its own: "While X has its merits,", "Of course, every situation is different.", "That said, there's no one-size-fits-all answer."
  - Fix, for example: [Name the real exception if the source gives one, for example: "Weekly releases suit teams with automated tests. Teams that test by hand may need a longer cycle." With no known exception, cut the concession: "Most teams benefit from weekly releases."]

## Honesty & Evidence

- **Fabricated Specifics**: invented numbers, testimonials, names, dates, or features that look realistic but are not real.
  - Fix, for example: If no real customer exists, write no number and no quote. Say what the product does instead. Any real statistic needs a real source (R-17, R-36).
- **Speculative Gap-Filling**: when the writer does not know a fact, they write a sentence about not knowing it, then invent plausible filler: "the company was likely founded in the 1990s", "she maintains a low profile".
  - Fix, for example: The founding details are not documented in our sources. (Or omit the sentence entirely. State a date only if a source provides one.)
- **Generic Positive Conclusion**: "The future looks bright", "Exciting times lie ahead", "This is a major step in the right direction".
  - Fix, for example: (Cut the sentence. End on the last concrete fact, or state real plans if they exist.)
- **Knowledge-Cutoff Disclaimers**: model caveats left inside a deliverable: "As of my last update", "As of my knowledge cutoff", "I don't have access to real-time data", "I cannot browse the internet, but".
  - Fix, for example: [Verify the number with the user or the source, then state it plainly: "The API supports three regions." If it cannot be verified, leave the number out (R-17).]

## Hygiene & Markdown

- **Em Dashes**: the em dash character (`—`) used as an aside or connector: *"institutions — not the people — continue"*.
  - Fix, for example: The policy, announced without warning, affects thousands of workers.
- **Boldface Overuse**: every key term bolded mechanically: **"OKRs**, **KPIs**, **BMC**".
  - Fix, for example: It blends OKRs, KPIs, and visual strategy tools for planning.
- **Excessive Quotation Marks**: long text studded with quotation marks: quoting words that do not need quoting, scare quotes around ordinary terms, and quotes used as a default for emphasis or hedging. The page reads quoted rather than written.
  - Fix, for example: The solution streamlines your workflow so you can focus on what matters.
  - Not a ban: dialogue, short stories, quoted real sources, and titles of works keep their quotes. The tell is quotes doing the work the sentence should do. One scare quote used once for a real reason is fine; a cluster of them is not. Minimize, do not strip quotes that carry meaning.
- **Inline-Header Lists**: list items that start with a bolded header followed by a colon: "- **User Experience:** The UX has been improved".
  - Fix, for example: The update improves the interface, speeds up load times, and encrypts data in transit.
- **Title Case in List Elements**: capitalizing every word in bullet items, feature cards, or body list entries: "- Comprehensive Security Audits Across All Repositories".
  - Fix, for example: - Comprehensive security audits across all repositories
  - Not a ban: proper nouns, acronyms, and genuine publication titles keep their capitalization. The tell is capitalizing every word in a regular list item or feature bullet.
- **Emojis in Headings**: decoration emojis leading headings or bullets: 🚀 Launch, 💡 Key insight, ✅ Next steps.
  - Fix, for example: The product ships in Q3. User research showed a preference for simple pricing.
- **Filler Phrases**: "In order to" for "to", "Due to the fact that" for "because", "At this point in time" for "now", "It is important to note that" for nothing.
  - Fix, for example: To reach this goal, we need more data.
- **Excessive Hedging**: multiple qualifiers stacked on one claim: "could potentially possibly", "may perhaps".
  - Fix, for example: This may be why the feature went unused.
- **Colon-Reveal Headings**: a heading built as a metaphor, a colon, then the real topic: "The Elephant in the Server Room: Why Latency Matters", "The Silent Killer: Slow Builds", "Beyond the Dashboard: Rethinking Analytics".
  - Fix, for example: ## Why your builds are slow
  - Not a ban: a colon that separates a product name from its description ("Starter: for teams of three") is a label. So is a headline that states a specific benefit or asks a question the section answers.
- **Template Section Names**: sections named after the shape of an essay instead of their content: "Introduction", "Overview", "Key Takeaways", "Final Thoughts", "Conclusion", "Wrapping Up".
  - Fix, for example: (Cut the section. If the page needs a summary, put one line at the top, where it saves the reader time.)
  - Not a ban: formats with a fixed convention keep their names: an academic paper, a README, an API reference. The tell is essay scaffolding on a landing page, a blog post, or an email.
- **Bullets for an Argument**: reasoning chopped into bullet points, so each step of an argument becomes a separate fragment with no "because" or "so" between them.
  - Fix, for example: Users drop off at signup because the form asks for twelve fields. Shorter forms convert better, so cut the fields we do not need.
  - Not a ban: steps, options, specs, and checklists belong in lists.
- **Exclamation Stacking**: exclamation marks on neutral statements, several to a paragraph: "Setup takes two minutes! You'll love the new dashboard!"
  - Fix, for example: Dark mode is live for everyone today.
  - Not a ban: one exclamation in a voice that is genuinely excited, or in dialogue, can stay. The tell is one on every line. Minimize, do not strip every one.
- **Line-Per-Sentence Posts**: a social post with every sentence on its own line: a one-line hook, a blank line, "Here's what I learned:", a numbered list, an "Agree?" ending, and a wall of hashtags.
  - Fix, for example: We rewrote our onboarding last month and cut the signup form to three fields. Shorter forms won. Has anyone seen the opposite? #onboarding
  - Not a ban: a single line set apart for emphasis is fine, and so is a user's own posting style when they supply a sample. The tell is the whole template at once.
