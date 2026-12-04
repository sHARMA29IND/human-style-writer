#!/usr/bin/env python3
"""Deterministic style linter for common AI-text statistical and lexical tells.

Copyright (c) 2026 Sahil Sharma
Licensed under the MIT License. See LICENSE file in the project root.
"""

import json
import re
import statistics
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
CONFIG_PATH = SKILL_ROOT / "assets" / "rules_config.json"

# --- Load config (patterns + profile thresholds) ---

def _load_config() -> dict:
    if CONFIG_PATH.exists():
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    return {}

_CONFIG = _load_config()


def _patterns(key: str) -> list[str]:
    """Return pattern list from config, falling back to hardcoded defaults."""
    return _CONFIG.get("patterns", {}).get(key, [])


def _profile_cfg(profile: str) -> dict:
    return _CONFIG.get("profiles", {}).get(profile, _CONFIG.get("profiles", {}).get("default", {}))


# --- Hardcoded fallback patterns (used if config missing) ---

_BUZZWORDS_DEFAULT = [
    r"\bdelve(?:s|d|ing)?\b", r"\btapestry\b", r"\bunderscore(?:s|d|ing)?\b",
    r"\bpivotal\b", r"\bmultifaceted\b", r"\bfoster(?:s|ed|ing)?\b",
    r"\bnuanced\b", r"\btestament\b", r"\blandscape\b",
    r"\belevat(?:e|es|ed|ing)\b", r"\bseamless(?:ly)?\b",
    r"\bdouble-edged sword\b", r"\bgame[- ]changer\b",
    r"\bvibrant ecosystem\b", r"\bprofound impact\b", r"\bcrucial role\b",
]
_HEDGES_DEFAULT = [
    r"\bit is important to note\b", r"\bit(?:'s| is) worth noting\b",
    r"\bcan potentially\b", r"\boften tends to\b",
    r"\bin today(?:'s|s) (?:fast-paced|digital|modern) world\b",
    r"\blet(?:'s| us) (?:dive|delve) (?:in|into)\b",
    r"\bplays a (?:crucial|vital|key) role\b",
]
_CONTRASTIVE_DEFAULT = [
    r"\bnot\s+(?:just|only|merely)\b[^.!?]{1,65}\bbut\b",
    r"\bit(?:'s| is)\s+not\s+about\b[^.!?]{1,65}[—\-:,]\s*it(?:'s| is)\s+about\b",
]
_PARTICIPLES_DEFAULT = [
    r",\s+(?:highlighting|ensuring|showcasing|underscoring|fostering|"
    r"demonstrating|reflecting|enabling|emphasizing|paving the way)\b[^.!?]*[.!?]"
]
_SIGNPOSTS_DEFAULT = [
    r"\bmoreover\b", r"\bfurthermore\b", r"\badditionally\b",
    r"\bultimately\b", r"\bconsequently\b",
    r"\bon the other hand\b", r"\bin conclusion\b",
]
_NOMINALIZATIONS_DEFAULT = [
    r"\butilization\b", r"\bimplementation\b", r"\boptimization\b",
    r"\bfacilitation\b", r"\bmaximization\b", r"\bstreamlining\b",
    r"\bleveraging\b", r"\bsynerg(?:y|ies|ize)\b",
]
_TRIADS_DEFAULT = [r"\b[A-Za-z-]+,\s+[A-Za-z-]+,\s+and\s+[A-Za-z-]+\b"]


def _get(key: str, default: list[str]) -> list[str]:
    return _patterns(key) or default


# --- Core helpers ---

def split_sentences(text: str) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text.strip())
    if not cleaned:
        return []
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'\(])", cleaned)
    return [p.strip() for p in parts if len(re.findall(r"\b\w+\b", p)) >= 2]


def find_matches(patterns: list[str], text: str) -> list[str]:
    hits = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            hits.append(m.group(0))
    return hits


# --- Main audit function ---

def audit_text(text: str, profile: str = "default") -> dict:
    cfg = _profile_cfg(profile)

    # Thresholds (fall back to hardcoded if config missing)
    min_stdev      = cfg.get("min_sentence_stdev", 4.5)
    min_para_cv    = cfg.get("min_paragraph_cv", 0.15)
    max_signpost   = cfg.get("max_signpost_per_100", 0.8)
    max_em_dash    = cfg.get("max_em_dash_per_100", 1.2)
    max_nominal    = cfg.get("max_nominalization_per_100", 2.0)
    max_triads     = cfg.get("max_triads_per_100", 0.8)

    words = re.findall(r"\b[\w'-]+\b", text)
    word_count = len(words)
    sentences = split_sentences(text)
    sent_lengths = [len(re.findall(r"\b[\w'-]+\b", s)) for s in sentences]

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    para_lengths = [len(re.findall(r"\b[\w'-]+\b", p)) for p in paragraphs]
    substantive_paras = [n for n in para_lengths if n >= 20]

    issues = []

    # 1. Sentence burstiness
    sent_stdev = round(statistics.stdev(sent_lengths), 2) if len(sent_lengths) >= 2 else 0.0
    if len(sent_lengths) >= 4 and sent_stdev < min_stdev:
        issues.append({
            "rule": "low_burstiness",
            "detail": f"Sentence length stdev is {sent_stdev} across {len(sent_lengths)} sentences (target >= {min_stdev}).",
            "fix": "Mix short 4-7 word sentences with longer clauses to break metronomic rhythm.",
        })

    # 2. Paragraph weight symmetry
    para_cv = None
    if len(substantive_paras) >= 3:
        mean_p = statistics.mean(substantive_paras)
        para_cv = round(statistics.stdev(substantive_paras) / mean_p, 2) if mean_p else 0.0
        if para_cv < min_para_cv:
            issues.append({
                "rule": "uniform_paragraphs",
                "detail": f"Paragraph length CV is {para_cv} (target >= {min_para_cv}).",
                "fix": "Split or merge paragraphs so visual pacing varies.",
            })

    # 3. Alignment buzzwords
    buzz_hits = find_matches(_get("buzzwords", _BUZZWORDS_DEFAULT), text)
    if buzz_hits:
        issues.append({
            "rule": "alignment_buzzwords",
            "detail": f"Found {len(buzz_hits)} cliché/buzzword hit(s): {sorted(set(h.lower() for h in buzz_hits))}",
            "fix": "Replace with plain verbs or concrete domain-specific nouns.",
        })

    # 4. Hedges & meta-announcements
    hedge_hits = find_matches(_get("hedges_and_scaffolding", _HEDGES_DEFAULT), text)
    if hedge_hits:
        issues.append({
            "rule": "hedges_and_scaffolding",
            "detail": f"Found filler phrasing: {hedge_hits}",
            "fix": "Delete the scaffolding phrase and state the claim directly.",
        })

    # 5. Contrastive framing loops
    contrast_hits = find_matches(_get("contrastive_loops", _CONTRASTIVE_DEFAULT), text)
    if contrast_hits:
        issues.append({
            "rule": "contrastive_loop",
            "detail": f"Found {len(contrast_hits)} contrastive framing pivot(s): {contrast_hits}",
            "fix": "State what the thing actually is without the 'not just X, but Y' setup.",
        })

    # 6. Trailing participial endings
    participle_hits = find_matches(_get("trailing_participles", _PARTICIPLES_DEFAULT), text)
    if participle_hits:
        issues.append({
            "rule": "trailing_participle",
            "detail": f"Found {len(participle_hits)} trailing -ing clause(s): {participle_hits}",
            "fix": "End on the main verb or split the consequence into a new sentence.",
        })

    # 7. Heavy signposting
    signpost_hits = find_matches(_get("signposts", _SIGNPOSTS_DEFAULT), text)
    signpost_rate = round((len(signpost_hits) / max(word_count, 1)) * 100, 2)
    if len(signpost_hits) >= 2 and signpost_rate > max_signpost:
        issues.append({
            "rule": "heavy_signposting",
            "detail": f"Signpost density is {signpost_rate}/100 words ({signpost_hits}).",
            "fix": "Cut formal connectors and rely on logical flow or plain 'And/But'.",
        })

    # 8. Em-dash overuse
    em_dashes = len(re.findall(r"—|--", text))
    em_dash_rate = round((em_dashes / max(word_count, 1)) * 100, 2)
    if em_dashes >= 3 and em_dash_rate > max_em_dash:
        issues.append({
            "rule": "em_dash_overuse",
            "detail": f"Found {em_dashes} em-dashes ({em_dash_rate}/100 words).",
            "fix": "Replace excess em-dashes with periods, commas, or parentheses.",
        })

    # 9. Nominalizations
    nominal_hits = find_matches(_get("nominalizations", _NOMINALIZATIONS_DEFAULT), text)
    nominal_rate = round((len(nominal_hits) / max(word_count, 1)) * 100, 2)
    if nominal_rate > max_nominal:
        issues.append({
            "rule": "nominalizations",
            "detail": f"Found {len(nominal_hits)} nominalization(s) at {nominal_rate}/100 words: {sorted(set(h.lower() for h in nominal_hits))}",
            "fix": "Replace 'utilization' with 'use', 'implementation' with 'build', etc.",
        })

    # 10. Rule-of-three triads
    triad_hits = find_matches(_get("triads", _TRIADS_DEFAULT), text)
    triad_rate = round((len(triad_hits) / max(word_count, 1)) * 100, 2)
    if triad_rate > max_triads:
        issues.append({
            "rule": "rule_of_three_triads",
            "detail": f"Found {len(triad_hits)} triad(s) at {triad_rate}/100 words.",
            "fix": "Break tidy three-item lists into asymmetric groupings.",
        })

    return {
        "passed": len(issues) == 0,
        "profile": profile,
        "metrics": {
            "words": word_count,
            "sentences": len(sent_lengths),
            "sentence_length_stdev": sent_stdev,
            "paragraphs": len(paragraphs),
            "paragraph_length_cv": para_cv,
            "em_dashes": em_dashes,
            "nominalizations": len(nominal_hits),
            "triads": len(triad_hits),
        },
        "issues": issues,
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="Style audit for AI-text tells.")
    parser.add_argument("file", nargs="?", help="Text file to audit (reads stdin if omitted).")
    parser.add_argument(
        "--profile", default="default",
        choices=["default", "technical", "fiction", "strict"],
        help="Audit strictness profile (default: default).",
    )
    args = parser.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    report = audit_text(text, profile=args.profile)
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
