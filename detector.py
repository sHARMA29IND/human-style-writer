import re
import math
from collections import Counter

def analyze_text(text):
    words = re.findall(r'\b\w+\b', text.lower())
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    
    results = {}

    # 1. Burstiness: humans vary sentence length more than LLMs tend to
    sent_lens = [len(re.findall(r'\b\w+\b', s)) for s in sentences if s]
    if len(sent_lens) > 1:
        mean_len = sum(sent_lens) / len(sent_lens)
        variance = sum((l - mean_len) ** 2 for l in sent_lens) / len(sent_lens)
        results['sentence_length_variance'] = round(variance, 2)
        results['avg_sentence_length'] = round(mean_len, 2)

    # 2. Repetition / vocabulary diversity (type-token ratio)
    if words:
        ttr = len(set(words)) / len(words)
        results['type_token_ratio'] = round(ttr, 3)

    # 3. Check for invisible/zero-width unicode characters
    # (a real watermarking technique some tools use)
    zero_width_chars = ['\u200b', '\u200c', '\u200d', '\ufeff', '\u2060']
    found_invisible = [c for c in zero_width_chars if c in text]
    results['invisible_unicode_found'] = found_invisible

    # 4. Common AI phrase patterns (weak signal, lots of false positives)
    ai_markers = [
        "it's important to note", "in conclusion", "furthermore",
        "as an ai", "i cannot", "delve into", "tapestry", "boasts"
    ]
    hits = [m for m in ai_markers if m in text.lower()]
    results['common_ai_phrases_found'] = hits

    return results


if __name__ == "__main__":
    sample = input("Paste text to analyze: ")
    report = analyze_text(sample)
    print("\n--- Analysis ---")
    for k, v in report.items():
        print(f"{k}: {v}")
