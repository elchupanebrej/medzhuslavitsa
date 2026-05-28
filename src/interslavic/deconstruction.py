import re


def deconstruct_dict(word: str, mapping: dict[str, str]) -> str:
    for key, replacement in mapping.items():
        word = re.sub(key, replacement, word)
    return word


def deconstruct_dict_with_lookahead(word: str, mapping: dict[str, str], lookahead_pattern: str) -> str:
    for key, replacement in mapping.items():
        word = re.sub(f"{key}(?={lookahead_pattern})", replacement, word)
    return word


def deconstruct_dict_with_multi_lookahead(word: str, mapping: dict[str, str], lookahead_patterns: list[str]) -> str:
    for pattern in lookahead_patterns:
        for key, replacement in mapping.items():
            word = re.sub(f"{key}(?={pattern})", replacement, word)
    return word
