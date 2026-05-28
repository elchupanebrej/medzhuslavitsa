from __future__ import annotations

import re
from typing import Protocol, Union, Iterator, Callable

from typing_extensions import runtime_checkable


@runtime_checkable
class Word(Protocol):
    capitalised: bool
    word: str

@runtime_checkable
class Chunk(Protocol):
    chunk: str

class WordImpl:
    def __init__(self, word: str):
        self.word = word.lower()
        self.capitalised = word[0].isupper()

    def __str__(self):
        return (self.word[0].upper() if self.capitalised else self.word[0]) + self.word[1:]

    def __repr__(self):
        return f"Word(word='{self}', capitalised={self.capitalised})"

class ChunkImpl:
    def __init__(self, chunk: str):
        self.chunk = chunk

    def __str__(self):
        return self.chunk

    def __repr__(self):
        return f"Chunk(chunk='{self.chunk}')"


class TextTransliterator:
    def __init__(self, transliterator: Callable[[str], str]):
        self.transliterator = transliterator

    def transliterate(self, text: str) -> str:
        words_and_chunks: Iterator[Word|Chunk] = self.split_words_and_chunks(text)

        def transliterated_tokens(tokens=words_and_chunks):
            for token in tokens:
                if isinstance(token, Word):
                    transliterated_word = self.transliterator(token.word)
                    position_to_capitalise = self.first_word_char_pos(transliterated_word)
                    if position_to_capitalise is not None and token.capitalised:
                        transliterated_word = (
                            transliterated_word[:position_to_capitalise] +
                            transliterated_word[position_to_capitalise].upper() +
                            transliterated_word[position_to_capitalise + 1:]
                        )
                    yield transliterated_word
                elif isinstance(token, Chunk):
                    yield token.chunk

        return "".join(transliterated_tokens())

    @staticmethod
    def split_words_and_chunks(text: str) -> Iterator[Word| Chunk]:
        pattern = re.compile(r"\b(?P<word>('|\w)+)\b|(?P<chunk>[^\w]+)")

        for match in pattern.finditer(text):
            if group:=match.group("word"):
                yield WordImpl(group)
            elif group:=match.group("chunk"):
                yield ChunkImpl(group)

    @staticmethod
    def first_word_char_pos(text: str) -> int | None:
        match = re.search(r'\w', text)
        return match.start() if match else None