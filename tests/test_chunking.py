"""Tests for sentence-packed model chunks."""

from piitag._chunking import chunk_ranges, sentences
from piitag._utf16 import UTF16Text


def _chunks(value: str, **kwargs: int) -> list[str]:
    text = UTF16Text(value)
    return [text.slice(a, b) for a, b in chunk_ranges(text, **kwargs)]


def _sentences(value: str) -> list[str]:
    text = UTF16Text(value)
    return [text.slice(a, b) for a, b in sentences(text)]


def test_packs_whole_sentences_and_carries_one() -> None:
    first = "The shipment left Rotterdam on Tuesday."
    second = "Our contact there is Sophie Dubois."
    third = "She can be reached at the Prinsengracht 263 office in Amsterdam."
    fourth = "Delivery is expected by Friday."
    value = f"{first} {second} {third} {fourth}"
    assert _chunks(value, max_chars=100, carry=1) == [
        f"{first} {second}",
        f"{second} {third}",
        f"{third} {fourth}",
    ]
    assert len(_chunks(value, max_chars=100, carry=0)) == 2


def test_short_and_empty_text() -> None:
    value = "Email Anna at anna@example.com."
    assert _chunks(value) == [value]
    assert _chunks("") == []


def test_titles_and_initials_do_not_end_a_sentence() -> None:
    assert _sentences(
        "Please call Dr. Emily Chen. She is in. Ask J. R. Smith too."
    ) == [
        "Please call Dr. Emily Chen.",
        "She is in.",
        "Ask J. R. Smith too.",
    ]
    assert _sentences("Version 3.5 shipped. Done") == [
        "Version 3.5 shipped.",
        "Done",
    ]


def test_lines_quotes_and_cjk() -> None:
    assert _sentences("Speaker 1: hi\nSpeaker 2: hello there") == [
        "Speaker 1: hi",
        "Speaker 2: hello there",
    ]
    assert _sentences('He said "stop." Then he left!') == [
        'He said "stop."',
        "Then he left!",
    ]
    assert _sentences("田中さんに会いました。明日は休みです。") == [
        "田中さんに会いました。",
        "明日は休みです。",
    ]


def test_long_sentence_is_cut_at_words() -> None:
    words = " ".join(f"word{n}" for n in range(1, 61))
    out = _chunks(words, max_chars=50, carry=0)
    assert all(len(UTF16Text(chunk)) <= 50 for chunk in out)
    assert " ".join(out) == words


def test_chunks_cover_the_text_in_utf16_units() -> None:
    text = UTF16Text("😀 Anna met Bob at noon. " * 40 + "Thanks, Carl")
    for max_chars, carry in [(30, 0), (100, 1), (200, 2), (150, 1)]:
        covered: set[int] = set()
        for start, end in chunk_ranges(text, max_chars, carry):
            assert end - start <= max_chars
            covered.update(range(start, end))
        assert all(
            index in covered or text.is_whitespace_at(index)
            for index in range(len(text))
        )
