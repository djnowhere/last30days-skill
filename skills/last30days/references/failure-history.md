# Failure History - Incident Forensics

> Loaded on demand. This file is the historical record behind the one-line
> pointers in SKILL.md. Nothing here is instructional on its own - the rules
> these incidents produced live in SKILL.md (the LAWs, gates, and checklists).
> History is preserved because each incident is the evidence for a rule; when
> a rule is questioned, this is where its receipts are.

## The 0/8 regression (2026-04-18, public v3.0.6)

On 8 consecutive public invocations, Opus 4.7 treated `/last30days` as a generic research keyword and improvised. Every single run violated LAW 2 (invented titles like "The headline", "Kanye West: the last 30 days"), LAW 4 (section headers like "Why he is everywhere this month", "1. gstack dominates", "The 'Homecoming' peak"), or both. One run (Matt Van Horn) skipped Step 0.5 / Step 0.55 entirely and ran the engine bare with zero resolution flags. Another (Garry Tan) leaked a trailing `Sources:` block despite LAW 1 reinforcement at four tiers. Two runs (Peter Steinberger, Kanye vs Kim) landed on a stale `~/.openclaw/skills/last30days/` engine copy via a self-written path-discovery loop.

The 10/10 beta validation from 2026-04-18 and the 0/8 public v3.0.6 regression from the same day had THE SAME MODEL and SIMILAR SKILL.md CONTENT; the delta is the three structural anchors v3.0.7 restored (badge, SKILL_DIR substitution, the do-not-improvise preface).

The regression produced outputs with section headers like "The headline", "Why he is everywhere", "1. gstack dominates", "The 'Homecoming' peak". Direct cause: the badge anchor was absent.

## The v3.0.8 hoist

The OUTPUT CONTRACT anchors used to live at line 1094 of SKILL.md. Three independent Opus 4.7 self-debugs on 2026-04-18 confirmed the file was too long to reach them before synthesis. Moved to the top in v3.0.8. Every canonical-compliance failure in v3.0.6 and v3.0.7 traced to the LAWs being too deep in the file to stay in context at emission time.

## Steinberger #2 (2026-04-18): stripped bold, blog-post headers, checklist skip

Model resolved the skill-vs-personal-memory formatting conflict as "memory wins" and stripped all bold, producing narrative-with-section-headers instead of the canonical bold-lead-in paragraphs. It emitted `Headline`, `What he is actually saying`, `Cross-source corroboration`, `Where evidence is thin`, `Bottom line` on a GENERAL query.

On pre-flight, the model read the X-handle subsection literally, stopped there, and skipped the rest of the checklist. The model admitted on debug: "I treated the 'X handle resolution' section as the full contract for pre-flight resolution and didn't --help the script to see what else existed." Result: weak Reddit targeting, no GitHub person-mode scoping, no related-voices enrichment, and a thin corpus.

## Steinberger #3 (2026-04-18): the WebSearch Sources mandate

Model's self-debug named the verbatim WebSearch tool reminder ("CRITICAL REQUIREMENT: ... you MUST include a 'Sources:' section ...") as the reason the trailing Sources block appeared. LAW 1's verbatim-pattern override exists so there is no ambiguity at synthesis time.

## LAW 1 trailing-Sources violations (2026-04-18)

Peter Steinberger run 1 emitted a 9-item Sources list; Peter Steinberger run 2, post plan 008, emitted a 7-item Sources list. Three tiers of LAW 1 reinforcement were not enough; the post-synthesis self-check was added as the fourth tier. (The 2026-07-30 LAW 1 A/B/C/D experiment later showed the reinforcement tiers had no measurable effect on current models - the structural anchors carry the behavior.)

## Hermes evidence dump (2026-04-19)

Two consecutive `/last30days Hermes Agent (Actual) Use Cases` runs returned the raw `## Ranked Evidence Clusters` block verbatim as user output, with 8 cluster entries carrying `(score N, M items, sources: ...)` tuples and `- Uncertainty: single-source` lines. Root cause: the prior canonical-boundary text said "Pass through the lines ABOVE this boundary verbatim," which the model scoped broadly to include the scratchpad. The current boundary text and LAW 6 scope pass-through to the PASS-THROUGH FOOTER block only. A third run on the same topic framed as "Hermes Workflows" produced the correct `What I learned:` prose synthesis, which is the shape every run must produce.

## LAW 7 provider trap (2026-04-19, Hermes Run 1)

The model called the engine bare with no `--plan`, no pre-flight handle resolution. The engine emitted a stderr warning ("No --plan and no LLM provider configured. Using deterministic fallback...") which the model read as a capability constraint ("I don't have a key, I can't do LLM stuff") instead of as what it actually was: a reminder that the reasoning model skipped its own planning step. The misread came from the word "provider" - the engine uses "provider" to mean "the key for the engine's INTERNAL planner," but the model parsed it as "I need a provider to plan at all." You do not. You ARE the provider. Run 2 of the same topic (2026-04-19, framed as "best workflows") with the same model and same cache generated the plan itself via `--plan` and produced clean results - the delta was this step.

## LAW 8 inline-links saga (2026-04-20; renderer split 2026-06-25)

The citation rule originally lived in the CITATION PRIORITY block around line 1224 - below the chunked-read window - and four consecutive runs (Matt Van Horn, Peter Steinberger, Best Headphones, OpenClaw vs Hermes) skipped it because the model read lines 1-1000 and stopped ("I never reached line 1224"). Hoisting the rule into the same guaranteed-loaded band as LAWs 1-7 fixed that - it now enters context on every run. The 2026-06-25 split then added the visible-URL regime: a Codex run obeyed the hoisted rule and inline-linked every citation, but Codex prints the URL inline, so the output rendered as URL soup. The rule was firing; it had just assumed Claude Code's hidden-URL renderer. Same hoist pattern that solved v3.0.6 (invented titles), disaster #2 (stripped bold), disaster #3 (trailing Sources), and the Hermes 2026-04-19 evidence-dump disaster.

## LAW 9 five-run miss (2026-06-17)

Five consecutive runs (Kanye, Steinberger, Kevin Rose, Lan Xuezhao, Matt-vs-Trevin) shipped news-shaped reports that missed every funny comment, fabricated one citation URL, and leaked tooling meta-commentary - because the comment-weaving rule lived at line ~1189/1245, below the chunked-read window, and `## Best Takes` was empty (no in-subprocess fun scorer). The fix is two-part: the engine now always surfaces `## Top Community Comments` regardless of fun scoring, and LAW 9 hoists the weave-the-comments gate into the guaranteed-loaded band. Same hoist that fixed LAW 8.

## Fredy Montero setup skip (2026-06-22)

Model read "proceed to Step 0.5" in the branching rule and jumped there directly, bypassing `## Step 0: First-Run Setup Wizard`. Result: no browser cookie extraction, no yt-dlp, no Digg CLI install, WebSearch-only synthesis with no X/YouTube/TikTok data. Root cause: the branching rule named Step 0.5 as the next step without mentioning the wizard. Fix: the FIRST-RUN GATE and the updated branching rule.

## Birthday-gift keyword trap (2026-04-18)

The engine ran on the literal phrase "Birthday gift for 42 year old man" and returned 5 minutes of r/todayilearned / r/japannews / r/LivestreamFail noise because no human posts "I bought a 42 year old man a gift" on Reddit - r/todayilearned, r/japannews crime posts, r/LivestreamFail drama, none about gifts. Step 0.45's keyword-trap classes exist because of this run.

## GPT Image 2 peer miss (2026-04-22)

The model resolved `r/OpenAI, r/ChatGPT, r/singularity, r/ChatGPTpromptengineering` (all OpenAI-brand) and missed `r/StableDiffusion, r/midjourney, r/dalle2, r/aiArt` where prompting techniques are actually shared. The user had to manually prompt "check image generation reddits too" to get a usable run. Category-peer expansion (Step 0.55 § 2a) exists because of this run.

## Kevin Rose collision (2026-06-17)

"Kevin Rose" as a bare subquery returned 55 items with ~0 about the actual founder until every subquery was anchored to "Digg founder". The mandatory disambiguation rule in Step 0.75 exists because of this run.

## Stale-clone runs (2026-04-22)

Three test runs (Linear, Coinbase) loaded SKILL.md from `~/.claude/plugins/marketplaces/`, ran `--help` from the same stale path, did not see the `--competitors` flag that existed in the versioned cache, and fell back to a manual comparison plan. Result: 2 of 3 windows never invoked the feature they were asked to test. The STEP 0 stale-clone self-check exists because of this.

## Superseded: mention-count RECOMMENDATIONS display

The original THEN-section RECOMMENDATIONS display led with mention counts. It was superseded by the signal-weighted contract in `recommendations-mode.md` after the 2026-04-18 counting failure. Preserved verbatim for the record:

**If RECOMMENDATIONS** - Show specific things mentioned with sources:
```
🏆 Most mentioned:

[Tool Name] - {n}x mentions
Use Case: [what it does]
Sources: @handle1, @handle2, r/sub, blog.com

[Tool Name] - {n}x mentions
Use Case: [what it does]
Sources: @handle3, r/sub2, Complex

Notable mentions: [other specific things with 1-2 mentions]
```

**CRITICAL for RECOMMENDATIONS:**
- Each item MUST have a "Sources:" line with actual @handles from X posts (e.g., @LONGLIVE47, @ByDobson)
- Include subreddit names (r/hiphopheads) and web sources (Complex, Variety)
- Parse @handles from research output and include the highest-engagement ones
- Format naturally - tables work well for wide terminals, stacked cards for narrow
- **CRITICAL whitespace rule:** Never insert more than ONE blank line between any two content blocks. Comparison tables should immediately follow the preceding paragraph with exactly one blank line. Do NOT pad with 3-6 empty lines before tables.
