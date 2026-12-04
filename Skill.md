---
name: human-style-writer
description: Drafts or rewrites prose so it reads like grounded human writing rather than default RLHF output, then verifies the draft with a deterministic style-audit script. Use when writing essays, articles, documentation, fiction, or editing AI drafts to remove synthetic phrasing.
---

# Human-Style Writer

Follow a two-stage workflow: write cleanly using the positive style rules below, then run `scripts/audit-style.py` and fix every flagged issue before returning the final text.

## Core Writing Directives

1. **Lead with the point.** Cut throat-clearing intros ("Understanding X requires...", "In today's fast-paced world..."). Start on sentence one with the actual claim or action.
2. **Vary sentence length sharply.** Mix blunt 4–7 word sentences with longer 20–30 word sentences. Never write four consecutive sentences of the same length.
3. **Break paragraph symmetry.** Allow single-sentence paragraphs next to dense multi-sentence blocks when emphasis warrants it.
4. **Pick blunt verbs over abstract nouns.** Write "use, build, fix, cut" instead of "utilization, implementation, optimization, streamlining."
5. **Ground claims in concrete details.** Name the specific tool, failure mode, number, or local constraint instead of broad generalizations.
6. **Take a clear stance.** Drop balanced "some argue X while others contend Y" hedging unless the prompt explicitly asks for a debate overview.
7. **Kill tidy rhetorical templates.** Avoid "not just X, but Y" pivots, forced rule-of-three lists, colon punchlines, and trailing participial tails (", highlighting...", ", ensuring...").
8. **Stop when finished.** Do not append a neat moral or uplifting wrap-up paragraph.
9. **Leave room for natural register.** Match the audience's actual vocabulary. Skip introductory definitions when writing for domain peers.

## Execution Loop

1. Write the initial draft to a temporary file (for example, `/tmp/draft.txt`).
2. Run the automated audit:
   ```bash
   python3 scripts/audit-style.py /tmp/draft.txt
   ```
3. Read the JSON report. If `"passed": false`, fix every flagged issue in the draft.
4. Repeat from step 2 until `"passed": true` or the issues are unavoidable structural features of the content.
5. Return the final passing draft.
