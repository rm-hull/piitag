"""Sentence-packed chunking, ported from Swift ``Chunks.swift``."""

from __future__ import annotations

import regex  # type: ignore[import-untyped]

from ._utf16 import UTF16Text

MAX_CHARS = 150
CARRY = 1

_TERMINATORS = frozenset(".!?\u2026\u037e\u0589\u061f\u06d4\u0964\u0965")
# CJK full stops end a sentence with no space after them.
_SPACELESS = frozenset("\u3002\uff01\uff1f\uff0e")
_CLOSERS = frozenset(")]\"'\u2019\u201d\u00bb\u300d\u300f")
_ABBREVIATIONS = frozenset(
    {
        "mr",
        "mrs",
        "ms",
        "mx",
        "dr",
        "prof",
        "st",
        "jr",
        "sr",
        "sra",
        "srta",
        "mme",
        "mlle",
        "hr",
        "fr",
        "dhr",
        "mevr",
        "sig",
        "nr",
        "vs",
        "etc",
        "eg",
        "ie",
        "inc",
        "ltd",
        "co",
    }
)


def _is_abbreviation(text: UTF16Text, end: int) -> bool:
    """Is the word before the period at ``end`` a title or an initial?"""
    start = end
    while start > 0 and (
        text.is_word_char_at(start - 1) or text.scalar_at(start - 1) == "."
    ):
        start -= 1
    word = text.slice(start, end).replace(".", "")
    # Swift counts grapheme clusters, so use \X rather than len().
    graphemes = regex.findall(r"\X", word)
    if len(graphemes) == 1 and regex.match(r"\p{L}", word):
        return True
    return word.lower() in _ABBREVIATIONS


def sentences(text: UTF16Text) -> list[tuple[int, int]]:
    """Return whitespace-trimmed sentence ranges in UTF-16 units."""
    length = len(text)
    out: list[tuple[int, int]] = []
    start = 0

    def emit(end: int) -> None:
        nonlocal start
        s, e = start, end
        while s < e and text.is_whitespace_at(s):
            s += 1
        while e > s and text.is_whitespace_at(e - 1):
            e -= 1
        if e > s:
            out.append((s, e))
        start = end

    i = 0
    while i < length:
        unit = text.scalar_at(i)
        if unit == "\n":
            emit(i)
        elif unit in _SPACELESS:
            end = i + 1
            while end < length and text.scalar_at(end) in _CLOSERS:
                end += 1
            emit(end)
            i = end
            continue
        elif unit in _TERMINATORS:
            end = i + 1
            while end < length and (
                text.scalar_at(end) in _TERMINATORS or text.scalar_at(end) in _CLOSERS
            ):
                end += 1
            if (end == length or text.is_whitespace_at(end)) and not (
                unit == "." and _is_abbreviation(text, i)
            ):
                emit(end)
                i = end
                continue
        i += 1
    emit(length)
    return out


def _cut(start: int, end: int, text: UTF16Text, limit: int) -> list[tuple[int, int]]:
    """Split an over-long sentence at whitespace, or hard at ``limit``."""
    if end - start <= limit:
        return [(start, end)]
    out: list[tuple[int, int]] = []
    s = start
    while end - s > limit:
        e = s + limit
        while e > s + 1 and not text.is_whitespace_at(e):
            e -= 1
        if e <= s + 1:
            e = s + limit
        out.append((s, e))
        s = e
        while s < end and text.is_whitespace_at(s):
            s += 1
    if s < end:
        out.append((s, end))
    return out


def chunk_ranges(
    text: UTF16Text, max_chars: int = MAX_CHARS, carry: int = CARRY
) -> list[tuple[int, int]]:
    """Return the UTF-16 ranges to run through the model, in order."""
    length = len(text)
    if length <= max_chars:
        return [(0, length)] if length else []
    limit = max(1, max_chars)
    pieces = [piece for s, e in sentences(text) for piece in _cut(s, e, text, limit)]
    out: list[tuple[int, int]] = []
    i = 0
    while i < len(pieces):
        j = i
        while j + 1 < len(pieces) and pieces[j + 1][1] - pieces[i][0] <= max_chars:
            j += 1
        out.append((pieces[i][0], pieces[j][1]))
        if j == len(pieces) - 1:
            break
        i = max(i + 1, j + 1 - carry)
    return out
