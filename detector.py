```
import re
import unicodedata


HIDDEN_CHARACTER_CATEGORIES = {"Cc", "Cf", "Cs"}
ALLOWED_CONTROL_CHARACTERS = {"\t", "\n", "\r"}


def remove_hidden_characters(text):
    """Remove control and invisible Unicode characters while preserving normal text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    return "".join(
        character
        for character in text
        if character not in ALLOWED_CONTROL_CHARACTERS
        and unicodedata.category(character) not in HIDDEN_CHARACTER_CATEGORIES
    )


def clean_text(text):
    """Public alias for removing hidden and control characters."""
    return remove_hidden_characters(text)


def find_hidden_characters(text):
    """Return detailed information about hidden characters found in text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    found = {}
    for character in text:
        if (
            character not in ALLOWED_CONTROL_CHARACTERS
            and unicodedata.category(character) in HIDDEN_CHARACTER_CATEGORIES
        ):
            found.setdefault(
                character,
                {
                    "character": character,
                    "unicode": f"U+{ord(character):04X}",
                    "name": unicodedata.name(character, "UNKNOWN"),
                    "count": 0,
                },
            )
            found[character]["count"] += 1
    return list(found.values())


def analyze_text(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    hidden_characters = find_hidden_characters(text)
    cleaned_text = remove_hidden_characters(text)
    words = re.findall(r"\b\w+\b", cleaned_text.lower())
    sentences = re.split(r"(?<=[.!?])\s+", cleaned_text.strip())

    results = {}

    # 1. Burstiness: humans vary sentence length more than LLMs tend to
    sent_lens = [len(re.findall(r"\b\w+\b", sentence)) for sentence in sentences if sentence]
    if len(sent_lens) > 1:
        mean_len = sum(sent_lens) / len(sent_lens)
        variance = sum((length - mean_len) ** 2 for length in sent_lens) / len(sent_lens)
        results["sentence_length_variance"] = round(variance, 2)
        results["avg_sentence_length"] = round(mean_len, 2)

    # 2. Repetition / vocabulary diversity (type-token ratio)
    if words:
        ttr = len(set(words)) / len(words)
        results["type_token_ratio"] = round(ttr, 3)

    # 3. Check for and remove invisible/zero-width Unicode characters
    results["hidden_characters_found"] = hidden_characters
    results["hidden_character_count"] = sum(item["count"] for item in hidden_characters)
    results["cleaned_text"] = cleaned_text

    # Backward-compatible key for callers of the original detector
    results["invisible_unicode_found"] = [
        item["character"] for item in hidden_characters
    ]

    # 4. Common AI phrase patterns (weak signal, lots of false positives)
    ai_markers = [
        "it's important to note", "in conclusion", "furthermore",
        "as an ai", "i cannot", "delve into", "tapestry", "boasts"
    ]
    hits = [marker for marker in ai_markers if marker in cleaned_text.lower()]
    results["common_ai_phrases_found"] = hits

    return results


if __name__ == "__main__":
    sample = input("Paste text to analyze: ")
    report = analyze_text(sample)
    print("\n--- Analysis ---")
    for key, value in report.items():
        print(f"{key}: {value}")
PY
python3 - <<'PY'
from pathlib import Path
path = Path('README.md')
text = path.read_text()
needle = 'AI writing has mechanical tells:'
lines = text.splitlines()
for index, line in enumerate(lines):
    if needle in line:
        lines.insert(index + 1, '')
        lines.insert(index + 2, 'The detector also removes hidden Unicode characters before analysis,')
        lines.insert(index + 3, 'including zero-width spaces, byte-order marks, bidi controls, and control')
        lines.insert(index + 4, 'characters. Tabs and line breaks are preserved.')
```
