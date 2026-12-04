# Phase 1: Requirements elicitation log

Owner interview, 2026-11-30. Answers recorded as given; BA notes in *italics*. Feeds `01-hl-requirements.md`.

## Q1. The problem today

**Q:** When you want to know how your investments are doing right now, what do you actually do, step by step? And what's frustrating or missing about that?

**A:** Today I use a combination of tools like Monarch, Vanguard itself, and individual apps. None are giving me the exact overall view, history, attributes I want to see, as well as tax estimates, news on my largest individual holdings etc.

*BA notes:*
- *Current tools: Monarch (aggregator), Vanguard site, individual institution apps.*
- *Pain points: no single overall view; insufficient history; missing "attributes"; no tax estimates; no news on largest individual holdings.*
- ***New vs handoff:** tax estimates and holdings news were not in the handoff (the v0.2 draft lists tax reporting as out of scope). Needs clarifying before deciding scope.*
- *Monarch is a competitor/benchmark for "good enough": worth knowing what it does well.*

**Owner direction:** Treat requirements as starting from scratch. The handoff (and the v0.2 draft built from it) made too many assumptions; use it as background only.

## Q1b. "Attributes"

**Q:** What attributes do you mean? Two or three examples.

**A:** Expense ratio, dividend yield, industry concentration(s), P/E ratios. Even a section for AI review, recommendations, or commentary might be desirable but not critical.

*BA notes:*
- *Holding-level attributes: expense ratio, dividend yield, P/E.*
- *Portfolio-level analysis: industry/sector concentration (likely needs look-through into fund holdings for ETFs/mutual funds; to clarify later).*
- *Candidate feature: AI review/commentary/recommendations; owner rates it "desirable, not critical".*
- *Implies a security reference-data source beyond prices (fundamentals, fund metadata).*

## Q2. Success

**Q:** Six months after it's built and in regular use, what would make it worth building? What can you do or know then that you can't today?

**A:** I would want to see an overall view of my passive investments and attributes easily, in a format and view that I prefer and that makes sense to me, without a lot of extraneous information or features that come with the current apps I use. I would be able to see performance over time, but also with an enrichment of market or geopolitical influences, maybe pulled from an AI model or some other mechanism. I'm not sure on the details yet. I really want to just see an aggregate of all my investments and the performance history.

*BA notes:*
- ***Core success criterion (owner's words):** "see an aggregate of all my investments and the performance history."*
- *Quality goal: personalised, uncluttered, "only what I want"; minimalism is a requirement, not a nicety.*
- *Attributes visible easily alongside holdings.*
- *Candidate feature: context enrichment, explaining performance with market/geopolitical events (AI or other). Owner unsure on details → later slice candidate.*
- *"Passive investments" needs definition (Q2b).*

## Q2b. "Passive investments"

**Q:** (a) all investment/retirement accounts vs bank/card, (b) only index/buy-and-hold positions, or (c) other?

**A:** (a). I'm typically a long-term/passive investor, so that's mostly what I meant.

Additional feature raised: within the app, organise investments into different **sleeves**, even if they are in different portfolios (accounts), so I can monitor performance in line with individual investment theses.

*BA notes:*
- *Scope = all investment and retirement accounts, including individual stocks held in them. Bank/card out.*
- *User profile: long-term, buy-and-hold; daily trading features unnecessary.*
- ***Sleeves:** user-defined groupings that cut across accounts, each tied to an investment thesis, with performance tracked per sleeve. A first-class concept, not a filter. Details in Q2c.*

## Q2c. Sleeve rules

**Q:** (1) Can one holding be in multiple sleeves? (2) Split a position across sleeves? (3) Same ticker in two accounts in different sleeves? (4) Does a sleeve carry a thesis, target, or benchmark?

**A:** An investment should only be in one sleeve. So VOO would only be in one classified sleeve, for example. "One sleeve per holding" is incorrect, though: sleeves will contain multiple holdings; each holding maps to exactly one sleeve.

*BA notes (interpretation, confirmed with the owner by restating it):*
- *Many holdings → one sleeve. Each security belongs to exactly one sleeve.*
- *Classification is by security (ticker), across all accounts: VOO in the Roth and VOO in taxable are both in VOO's sleeve.*
- *No splitting a position across sleeves.*
- *Implied: every holding should belong to some sleeve, so an "Unassigned" default is needed.*
- *(4) thesis text / target / benchmark per sleeve: not answered yet → open item for detailed requirements.*

## Q3. Usage pattern

**Q:** How often would you open it? Laptop only or phone too? Only you, or others (partner, advisor)?

**A:** I would open this monthly, most likely. Potentially weekly, but that would be the high end. I want it accessible via browser (both laptop and phone), and a phone app as a second phase if possible, without paying to review and publish on an app store. We don't need discovery there just yet.

*BA notes:*
- *Frequency: monthly typical, weekly at most. **Implication:** data freshness of days (not real-time) is enough; a monthly refresh routine is acceptable as long as it's low effort.*
- *Access: web browser on laptop **and phone**, so a responsive UI is required.*
- ***Conflict:** phone access means the app must be reachable off the laptop, which conflicts with the local-only decision (NFR-3 / ADR-0001 D1). Hosting or remote access must be decided in Phase 1. With hosting, authentication becomes a requirement.*
- *Phone app = phase 2, no paid app-store publishing. An installable web app (PWA, added to the home screen) fits this without an app store.*
- *"No discovery yet": read as no need to research app-store/native options now.*
- *Other users: not answered → confirm.*
