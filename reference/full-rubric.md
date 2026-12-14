# Full 106-Point Human vs. AI Text Differentiation Rubric

Use this rubric only for comprehensive editorial audits. Markers labeled `[AUTO]` are already verified mechanically by `scripts/audit_style.py`; focus manual review on `[MANUAL]` markers.

## 1. Generation Mechanics & Statistical Signatures

1. `[MANUAL]` **Causal Generation Direction:** AI commits left-to-right token by token without revising earlier words; humans pause, cut, and reshape earlier sentences mid-thought.
2. `[MANUAL]` **Perplexity Profile:** AI stays inside a narrow low-perplexity band; human prose spikes unpredictably into unexpected word choices.
3. `[AUTO]` **Burstiness:** Humans alternate jaggedly between short punches and long clauses; AI smooths sentence length toward a steady average.
4. `[MANUAL]` **Probability Tail Cutoff:** Top-p/top-k sampling prunes rare tokens that produce eccentric human phrasing.
5. `[MANUAL]` **Subword Tokenization Blind Spots:** AI processes subword chunks rather than letters or syllables, stumbling on exact character constraints and strict meter.
6. `[MANUAL]` **Uniform Information Density:** AI distributes weight evenly across clauses; humans front-load urgency or bury leads.
7. `[MANUAL]` **Entropy Decay Over Length:** Long AI outputs condition on prior output and narrow lexical variety faster than human drafts.
8. `[MANUAL]` **Distributional Averaging:** AI pulls toward the corpus center; an individual human writes from one skewed slice of language.
9. `[MANUAL]` **Post-Training Persona Overlay:** RLHF/DPO layers a standardized helpful-assistant tone; human tone comes directly from intent.
10. `[MANUAL]` **Randomness vs. Creativity:** High sampling temperature breaks coherence; human creativity leaps conceptually while preserving the core thread.
11. `[MANUAL]` **Silent Structural Planning:** Humans hold unspoken endings and structural turns in working memory before writing word one.

## 2. Syntax, Rhythm & Punctuation

12. `[AUTO]` **Rule-of-Three Reflex:** AI groups adjectives and clauses into tidy triads ("fast, scalable, and reliable"); humans list items asymmetrically.
13. `[AUTO]` **Contrastive Framing Loops:** AI overuses "not just X, but Y" and "it isn't about X—it's about Y" pivots.
14. `[AUTO]` **Trailing Participial Clauses:** AI closes sentences with "-ing" tails (", highlighting...", ", ensuring...").
15. `[AUTO]` **Symmetric Em-Dash Habits:** Models insert em-dashes at predictable mid-sentence frequencies for dramatic reveals.
16. `[MANUAL]` **Parallel Clause Hygiene:** AI enforces textbook parallelism across paired phrases; natural human syntax occasionally runs slightly lopsided.
17. `[MANUAL]` **Colon-as-Punchline Tic:** AI stages dramatic reveals with colons ("The verdict: complete failure").
18. `[MANUAL]` **Sentence-Initial Conjunctions:** Humans start casually with "And", "But", or "Plus"; AI defaults to "However" or "Furthermore".
19. `[MANUAL]` **Intentional Fragments:** Humans drop blunt fragments for emphasis or impatience; AI reserves them mostly for ad copy.
20. `[MANUAL]` **Voice Consistency:** AI holds a flat active/passive ratio; humans drift naturally across paragraphs.
21. `[MANUAL]` **Punctuation Consistency:** AI rarely slips on Oxford comma uniformity, quote closure, or hyphen spacing.
22. `[AUTO]` **Spoken Stress Cadence:** Read aloud, AI often sounds metronomic (flagged partially via flat sentence-length streaks).

## 3. Vocabulary & Lexical Choices

23. `[AUTO]` **Alignment Buzzwords:** Disproportionate use of *delve, tapestry, underscore, pivotal, multifaceted, foster, nuanced, testament*.
24. `[AUTO]` **Abstract Nominalizations:** Heavy nouns ("utilization", "implementation", "optimization") instead of plain verbs ("use", "build", "fix").
25. `[AUTO]` **Dead Metaphor Recycling:** High-frequency clichés ("double-edged sword", "navigating a complex landscape").
26. `[MANUAL]` **Register Lock:** AI holds uniform formality from start to finish; humans blend casual idioms into technical prose.
27. `[AUTO]` **Textbook Collocations:** High-probability pairs ("crucial role", "profound impact", "vibrant ecosystem").
28. `[MANUAL]` **Forced Synonym Swapping:** Repetition penalties trigger clumsy swaps ("the canine", "the four-legged companion") where a human repeats "the dog".
29. `[AUTO]` **Hedge Stacking:** Piled qualifiers ("can potentially", "often tends to", "it is important to note").
30. `[AUTO]` **Routine Grandiosity:** Inflating ordinary work into "elevating", "transforming", or "redefining".
31. `[MANUAL]` **Dialect Homogenization:** Humans leak regional vocabulary ("prepone", "fortnight", "queue"); AI defaults to standardized international English.
32. `[MANUAL]` **On-the-Fly Neologisms:** Humans coin natural context-specific compounds; AI slang often sounds stiff or dated.
33. `[MANUAL]` **Profanity & Edge:** Humans deploy coarse phrasing rhythmically; AI avoids it or places it stiffly.
34. `[MANUAL]` **Concrete Mundane Naming:** Humans drop exact model numbers, local street names, and unglamorous tools; AI picks generic nouns.

## 4. Discourse Structure & Formatting

35. `[MANUAL]` **Five-Paragraph Essay Reflex:** AI defaults to intro, body, and summary even for brief topics.
36. `[AUTO]` **Heavy Signposting:** Overuse of "Moreover", "Furthermore", "Additionally", "Ultimately", and "On the other hand".
37. `[AUTO]` **Paragraph Weight Symmetry:** AI produces visually uniform block lengths; humans mix single lines with dense blocks.
38. `[MANUAL]` **Bold-Label Bullet Habit:** AI defaults to glossary bullets (`**Term:** Explanation`) where plain prose works better.
39. `[AUTO]` **Meta-Announcements:** Opening with empty scaffolding ("Understanding X involves examining several key dimensions").
40. `[AUTO]` **Tidy Uplifting Closings:** Appending a neat moral ("By embracing X, teams unlock lasting value") instead of stopping cleanly.
41. `[MANUAL]` **Exhaustive Padding:** Padding a narrow answer with adjacent background to appear thorough.
42. `[MANUAL]` **Uniform Heading Templates:** Matching every section header to the same grammatical mold.
43. `[MANUAL]` **Equal Subtopic Allocation:** Spending identical word counts on every bullet instead of dwelling on what matters most.
44. `[MANUAL]` **Organic Tangents:** Humans take brief side detours and circle back; AI stays glued to the prompt's semantic center.
45. `[MANUAL]` **Mirrored Comparisons:** AI gives balanced pros and cons; humans focus on one deal-breaking constraint.
46. `[MANUAL]` **Prompt Echoing:** Paraphrasing the prompt back in sentence one before answering.

## 5. Reasoning, Logic & Epistemics

47. `[MANUAL]` **Fluency-Accuracy Decoupling:** AI keeps polished, confident tone even when fabricating facts; humans turn tentative when guessing.
48. `[MANUAL]` **Genuine Confusion vs. Canned Disclaimers:** Humans admit specific gaps informally; AI inserts standardized caveats.
49. `[MANUAL]` **Sycophancy Bias:** Praising flawed premises ("Great observation!") instead of pushing back directly.
50. `[MANUAL]` **Backward Rationalization:** Humans argue backward from gut instinct; AI chains forward along plausible surface transitions.
51. `[MANUAL]` **Pattern Memorization Over Inspection:** Reciting textbook answers on slightly altered riddles or problems.
52. `[MANUAL]` **Implicit Real-World Constraints:** Violating unstated physical, budget, or logistical limits that humans enforce silently.
53. `[MANUAL]` **Exact Counting & State Tracking:** Drifting on character counts or multi-step state tracking without external tools.
54. `[MANUAL]` **Silent Self-Contradiction:** Smoothly contradicting an earlier paragraph over long generations without flagging the shift.
55. `[MANUAL]` **Scar-Tissue Edge Cases:** Experienced humans obsess over the weird failure mode that burned them once; AI describes average cases.
56. `[MANUAL]` **Anecdotal Weighting:** Humans weight vivid personal disasters heavily; AI weights aggregate consensus uniformly.
57. `[MANUAL]` **Correlation-as-Causation Drift:** Treating frequent training co-occurrence as direct causal linkage.
58. `[MANUAL]` **Standardized Refusal Walls:** Uniform policy refusal phrasing instead of negotiated situational boundaries.

## 6. Context, Memory & Continuity

59. `[MANUAL]` **Context-Window Cliff:** Dropping details outside active tokens versus human retention of emotionally salient events.
60. `[MANUAL]` **Lost-in-the-Middle Recall:** Lower recall for facts buried mid-context compared to start and end.
61. `[MANUAL]` **Unstated Shared History:** Humans write with compressed peer shorthand; AI over-explains unless given explicit history.
62. `[MANUAL]` **Live Temporal Grounding:** Effortless anchoring to today's weather, local news, or recent hours without explicit timestamps.
63. `[MANUAL]` **Embodied Physical Intuition:** Subtle physical or spatial awkwardness in text-reconstructed actions.
64. `[MANUAL]` **Stock Sensory Cues vs. Weird Details:** Textbook imagery ("rich aroma of freshly brewed coffee") instead of odd specifics (a flickering tube light).
65. `[MANUAL]` **Stateless Session Resets:** Resetting to a neutral baseline each session unless external memory is loaded.
66. `[MANUAL]` **Real-Time Social Calibration:** Humans shorten explanations immediately when sensing impatience; AI keeps steady verbosity.
67. `[MANUAL]` **Expert Over-Explanation:** Defining entry-level terms inside expert discussions to hedge for a general audience.
68. `[MANUAL]` **Multi-Layered Callbacks:** Unannounced inside jokes or cross-document callbacks meant for specific readers.
69. `[MANUAL]` **Real-World Interruptions:** Human drafts absorb environmental friction; AI runs in a sealed text loop.

## 7. Voice, Emotion & Perspective

70. `[MANUAL]` **Default Diplomatic Neutrality:** Leaning toward "some argue X while others contend Y" instead of taking a blunt stand.
71. `[MANUAL]` **Skin in the Game:** Human prose carries reputational and personal stakes; AI carries zero personal consequence.
72. `[MANUAL]` **Therapist-Style Validation vs. Messy Empathy:** Scripted validation ("It's completely understandable...") instead of grounded empathy.
73. `[MANUAL]` **Unmarked Deadpan Irony:** Humans leave dry sarcasm unflagged; AI winks or explains the joke.
74. `[MANUAL]` **Comedic Timing & Taboo Truth:** Human humor plays on discomfort and sharp timing; AI defaults to clean puns.
75. `[MANUAL]` **Showing vs. Labeling Emotion:** Humans leak tension through clipped verbs; AI labels feelings ("A wave of dread washed over him").
76. `[MANUAL]` **Petty, Unjustified Taste:** Humans hold arbitrary dislikes; AI manufactures objective-sounding rubrics for preferences.
77. `[MANUAL]` **Moral Resolution Bias:** Nudging messy narratives toward clean ethical lessons or redemption.
78. `[MANUAL]` **Audible Boredom vs. Flat Enthusiasm:** Constant synthetic energy from word one to the end.
79. `[MANUAL]` **Organic Self-Deprecation:** Casual self-undercutting versus scripted deference.
80. `[MANUAL]` **Restraint in Extreme Emotion:** Real accounts of shock or grief often fixate on flat mundane logistics; AI overwrites into melodrama.
81. `[MANUAL]` **Style Under Stress:** Human syntax shifts under fatigue or anger; AI preserves flat polish regardless of urgency.

## 8. Error Patterns & Failure Modes

82. `[MANUAL]` **Mechanical Keyboard Typos:** Adjacent-key slips and autocorrect errors absent from token sampling.
83. `[MANUAL]` **Phonetic & Homophone Confusion:** Mixing *loose/lose* or *their/there* from internal speech.
84. `[MANUAL]` **Plausible Citation Hallucination:** Inventing real-sounding author lists, DOIs, or URLs cleanly.
85. `[MANUAL]` **Degenerative Repetition Loops:** Locking into verbatim structural loops under edge decoding settings.
86. `[MANUAL]` **Cut-and-Paste Editing Scars:** Stray duplicated prepositions left behind from manual text moves.
87. `[MANUAL]` **Polished Arithmetic Bluffs:** Cleanly formatted derivations that quietly flip a sign or invent a sum.
88. `[MANUAL]` **Entity Blending:** Merging traits of two similarly named people, tools, or eras into one composite.
89. `[MANUAL]` **Structural vs. Casual Formatting Errors:** Broken markdown fences or runaway nesting versus sloppy human spacing.
90. `[MANUAL]` **Over-Literal Compliance:** Mechanically fulfilling an obvious typo instead of pausing to clarify.
91. `[MANUAL]` **Training-Cutoff Fossils:** Referring to past releases in the future tense or treating deprecated tools as current.

## 9. Revision, Intent & Authorship Process

92. `[MANUAL]` **Hidden Political Subtext:** Workplace signaling, self-protection, and status framing absent from literal prompt fulfillment.
93. `[MANUAL]` **Strategic Omission:** Leaving facts out intentionally for leverage, tact, or suspense.
94. `[MANUAL]` **Deliberate Rule-Breaking:** Breaking grammar intentionally for texture rather than following clean defaults.
95. `[MANUAL]` **Thinking Through Drafting:** Reversing or sharpening a thesis halfway through writing as flaws surface.
96. `[MANUAL]` **Cognitive Fatigue Curve:** Attention and precision tapering across long sessions versus flat token polish.
97. `[MANUAL]` **Source Friction:** Citing what was actually read and accessible rather than uniform parametric synthesis.
98. `[MANUAL]` **Audience-Specific Self-Censorship:** Editing around specific real readers rather than abstract global policies.
99. `[MANUAL]` **Creative Risk Tolerance:** Gambling on polarizing hooks instead of optimizing for broad average approval.

## 10. Cultural, Domain & Subcultural Grounding

100. `[MANUAL]` **Hyper-Recent Slang & Memes:** Fresh local slang and viral references deployed naturally within days.
101. `[MANUAL]` **Effortless Code-Switching:** Seamless mid-clause multilingual blending (e.g., Hinglish, Spanglish) following natural grammar.
102. `[MANUAL]` **Subcultural Shibboleths:** Insider shorthand used without explaining it back to insiders.
103. `[MANUAL]` **Lived Craft Friction:** Ugly real-world workarounds (a flaky dependency pin, a stripped bolt) over textbook procedures.
104. `[MANUAL]` **Generational Punctuation Tics:** Distinct cohort habits (lowercase aesthetics, trailing ellipses) versus ageless defaults.
105. `[MANUAL]` **Oral Community Cadence:** Cadence drawn from local speech communities rather than edited web documentation.
106. `[MANUAL]` **Irreproducible Personal Fingerprints:** Recurring personal crutches, pet peeves, and idiosyncratic metaphors across topics.
