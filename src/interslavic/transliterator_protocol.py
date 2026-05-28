from typing import Protocol


class ASCIITransLiteratorProtocol(Protocol):
    word_pattern: str

    def transliterate(self, word: str)-> str:
        """Transliterate a word to ASCII."""
        raise NotImplementedError
