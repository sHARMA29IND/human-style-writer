# human-style-writer

Drafts or rewrites prose so it reads like grounded human writing rather than default RLHF output. A deterministic style-audit script verifies every draft before it ships.

**Author:** Sahil Sharma  
**License:** MIT

---

## What it does

AI writing has mechanical tells: metronomic sentence length, buzzword clusters, contrastive framing loops ("not just X, but Y"), trailing participial clauses, heavy signposting. This project catches those tells with a zero-dependency Python linter and pairs it with an automated rewrite loop that calls any OpenAI-compatible LLM.

Two-stage workflow:

1. Write or generate a draft.
2. Run `audit-style.py` — it returns a structured JSON report and exits `1` if anything fails.
3. Fix flagged issues, re-run, repeat until `"passed": true`.

The rewrite loop (`rewrite-loop.py`) automates steps 1–3 against any local or cloud model.

---

## Requirements

- Python 3.8+
- No external dependencies for `audit-style.py` (stdlib only)
- An OpenAI-compatible API endpoint for `rewrite-loop.py` (Ollama, vLLM, OpenAI, Groq, etc.)

---

## Project structure

```
human-style-writer/
├── Skill.md                    # Agent skill definition (YAML frontmatter + writing directives)
├── LICENSE                     # MIT License
├── README.md                   # This file
│
├── scripts/
│   ├── audit-style.py          # Deterministic style linter — no dependencies, runs standalone
│   └── rewrite-loop.py         # Automated draft → audit → revise loop via LLM API
│
├── assets/
│   ├── style_prompt.md         # System prompt template for direct LLM use
│   └── rules_config.json       # Audit thresholds and regex patterns (all profiles)
│
└── reference/
    └── full-rubric.md          # 106-point human-vs-AI differentiation rubric
```

---

## Usage

### Standalone audit

```bash
# Audit a file
python3 scripts/audit-style.py my_draft.txt

# Pipe from stdin
cat my_draft.txt | python3 scripts/audit-style.py

# Use a stricter profile
python3 scripts/audit-style.py my_draft.txt --profile strict
```

Profiles: `default`, `technical`, `fiction`, `strict`

Exit code is `0` on pass, `1` on failure. Output is JSON:

```json
{
  "passed": false,
  "profile": "default",
  "metrics": { "words": 341, "sentences": 24, "sentence_length_stdev": 3.1, ... },
  "issues": [
    {
      "rule": "low_burstiness",
      "detail": "Sentence length stdev is 3.1 across 24 sentences (target >= 4.5).",
      "fix": "Mix short 4-7 word sentences with longer clauses to break metronomic rhythm."
    }
  ]
}
```

### Automated rewrite loop

```bash
# Draft from scratch (defaults to Ollama on localhost)
python3 scripts/rewrite-loop.py \
  --prompt "Explain how database indexes work" \
  --output result.txt \
  --report-out report.json

# Humanize an existing AI draft
python3 scripts/rewrite-loop.py \
  --input ai_draft.txt \
  --profile strict \
  --max-passes 3 \
  --output cleaned.txt

# Anchor to your personal writing style
python3 scripts/rewrite-loop.py \
  --prompt "Write about Docker networking" \
  --style-sample my_writing_sample.txt \
  --output result.txt
```

### Configure the LLM endpoint

Via flags or environment variables:

```bash
# Ollama (default)
export LLM_BASE_URL="http://localhost:11434/v1"
export LLM_MODEL="llama3.1"

# Groq (fastest hosted option)
export LLM_BASE_URL="https://api.groq.com/openai/v1"
export LLM_API_KEY="your-groq-api-key"
export LLM_MODEL="llama-3.1-8b-instant"

# OpenAI
export LLM_BASE_URL="https://api.openai.com/v1"
export LLM_API_KEY="your-openai-key"
export LLM_MODEL="gpt-4o-mini"
```

---

## Customizing rules

Edit `assets/rules_config.json` to adjust thresholds per profile or add domain-specific banned phrases — no Python changes needed.

```json
{
  "profiles": {
    "default": { "min_sentence_stdev": 4.5, "max_signpost_per_100": 0.8, ... }
  },
  "patterns": {
    "buzzwords": ["\\bpivotal\\b", "\\bnuanced\\b", ...]
  }
}
```

---

## What the audit checks

| Rule | What it catches |
|---|---|
| `low_burstiness` | Flat, metronomic sentence length (stdev too low) |
| `uniform_paragraphs` | All paragraphs nearly the same word count |
| `alignment_buzzwords` | RLHF-era clichés: *delve, tapestry, pivotal, nuanced, seamless* |
| `hedges_and_scaffolding` | Filler openers: *"It is important to note..."*, *"In today's fast-paced world..."* |
| `contrastive_loop` | "Not just X, but Y" and "it isn't about X — it's about Y" pivots |
| `trailing_participle` | Sentences ending in `, highlighting...`, `, ensuring...`, `, fostering...` |
| `heavy_signposting` | High density of *Moreover, Furthermore, Additionally, Ultimately* |
| `em_dash_overuse` | Too many em-dashes per 100 words |
| `nominalizations` | *utilization, implementation, optimization, leveraging* |
| `rule_of_three_triads` | Forced "X, Y, and Z" adjective lists |

The `reference/full-rubric.md` documents 106 total human-vs-AI markers — the 10 above are auto-checked; the rest are a manual editorial guide.

---

## License

MIT License — Copyright (c) 2026 Sahil Sharma. See [LICENSE](LICENSE).
