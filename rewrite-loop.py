#!/usr/bin/env python3
"""Automated generate/rewrite + deterministic style-audit loop for OpenAI-compatible APIs.

Copyright (c) 2026 Sahil Sharma
Licensed under the MIT License. See LICENSE file in the project root.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

# audit-style.py uses a hyphen, so we can't do a normal import — load it via importlib.
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("audit_style", SCRIPT_DIR / "audit-style.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
audit_text = _mod.audit_text


def load_skill_instructions() -> str:
    skill_path = SKILL_ROOT / "Skill.md"
    raw = skill_path.read_text(encoding="utf-8")
    # Strip YAML frontmatter before injecting as system prompt
    body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", raw, count=1, flags=re.DOTALL)
    # Remove the CLI execution section since this runner handles the loop itself
    body = re.split(r"\n## Execution Workflow\b", body, maxsplit=1)[0]
    return body.strip()


def call_chat_completion(
    base_url: str,
    api_key: str,
    model: str,
    messages: list[dict[str, str]],
    temperature: float = 0.7,
    timeout: int = 120,
) -> str:
    endpoint = base_url.rstrip("/") + "/chat/completions"
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }).encode("utf-8")

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    req = urllib.request.Request(endpoint, data=payload, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {endpoint}: {err_body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Failed to connect to {endpoint}: {exc.reason}") from exc

    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError(f"Unexpected API response structure: {data}") from exc


def build_system_prompt(style_sample: str | None) -> str:
    base = load_skill_instructions()
    extra = (
        "\n\nOutput ONLY the finished prose. Do not include meta-commentary, "
        "preambles, or explanations of what you changed."
    )
    if style_sample:
        extra += (
            "\n\n## Author Style Anchor\n"
            "Match the rhythm, bluntness, and sentence variance of this reference sample "
            "without copying its topic:\n\n"
            f"{style_sample.strip()}"
        )
    return base + extra


def build_revision_prompt(draft: str, report: dict[str, Any]) -> str:
    issues_json = json.dumps(report["issues"], indent=2)
    return (
        "The automated style audit flagged the following mechanical issues in your draft:\n\n"
        f"{issues_json}\n\n"
        "Rewrite the draft below to fix ONLY those flagged issues while keeping every factual "
        "claim and core argument intact. Return ONLY the revised text.\n\n"
        f"DRAFT:\n{draft}"
    )


def run_loop(
    user_task: str,
    base_url: str,
    api_key: str,
    model: str,
    profile: str,
    max_passes: int,
    temperature: float,
    style_sample: str | None = None,
) -> tuple[str, dict[str, Any]]:
    system_prompt = build_system_prompt(style_sample)
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_task},
    ]

    print(f"[pass 0] Generating initial draft via {model}...", file=sys.stderr)
    draft = call_chat_completion(base_url, api_key, model, messages, temperature=temperature)
    report = audit_text(draft, profile=profile)

    if report["passed"]:
        print("[pass 0] Audit PASSED on first attempt.", file=sys.stderr)
        return draft, report

    for step in range(1, max_passes + 1):
        rules = [i["rule"] for i in report["issues"]]
        print(
            f"[pass {step}/{max_passes}] Flagged {len(rules)} issue(s): {rules}. Revising...",
            file=sys.stderr,
        )
        rev_messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": build_revision_prompt(draft, report)},
        ]
        draft = call_chat_completion(
            base_url,
            api_key,
            model,
            rev_messages,
            temperature=max(0.4, temperature - 0.1),
        )
        report = audit_text(draft, profile=profile)
        if report["passed"]:
            print(f"[pass {step}/{max_passes}] Audit PASSED.", file=sys.stderr)
            return draft, report

    remaining = [i["rule"] for i in report["issues"]]
    print(
        f"[done] Reached max passes ({max_passes}). Remaining flags: {remaining}",
        file=sys.stderr,
    )
    return draft, report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Draft or rewrite prose with automated audit_style.py verification passes."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--prompt", help="Writing prompt to draft from scratch.")
    src.add_argument("--input", type=Path, help="Path to an existing draft file to humanize.")

    parser.add_argument(
        "--style-sample",
        type=Path,
        default=None,
        help="Optional path to a short sample of your natural writing to anchor voice.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional file path to save final text (prints to stdout if omitted).",
    )
    parser.add_argument(
        "--report-out",
        type=Path,
        default=None,
        help="Optional file path to save the final JSON audit report.",
    )
    parser.add_argument(
        "--profile",
        default="default",
        choices=["default", "technical", "fiction", "strict"],
        help="Audit strictness profile (default: default).",
    )
    parser.add_argument(
        "--max-passes",
        type=int,
        default=2,
        help="Max revision passes after initial draft (default: 2).",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1"),
        help="OpenAI-compatible base URL (env: LLM_BASE_URL, default: Ollama localhost).",
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("LLM_API_KEY", "local"),
        help="API key (env: LLM_API_KEY, default: 'local').",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("LLM_MODEL", "llama3.1"),
        help="Model ID (env: LLM_MODEL, default: llama3.1).",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="Sampling temperature for initial pass (default: 0.7).",
    )
    args = parser.parse_args()

    if args.input:
        source_text = args.input.read_text(encoding="utf-8")
        user_task = (
            "Rewrite the following draft so it sounds like natural, grounded human writing. "
            "Preserve all facts, numbers, and technical accuracy.\n\n"
            f"{source_text}"
        )
    else:
        user_task = args.prompt

    sample_text = args.style_sample.read_text(encoding="utf-8") if args.style_sample else None

    final_text, final_report = run_loop(
        user_task=user_task,
        base_url=args.base_url,
        api_key=args.api_key,
        model=args.model,
        profile=args.profile,
        max_passes=args.max_passes,
        temperature=args.temperature,
        style_sample=sample_text,
    )

    if args.report_out:
        args.report_out.write_text(json.dumps(final_report, indent=2), encoding="utf-8")

    if args.output:
        args.output.write_text(final_text + "\n", encoding="utf-8")
        print(f"Saved output to {args.output}", file=sys.stderr)
    else:
        print(final_text)

    sys.exit(0 if final_report["passed"] else 1)


if __name__ == "__main__":
    main()
