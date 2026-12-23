"""Integration tests requiring downloaded model assets."""

from pathlib import Path

import pytest

from piitag import Redact


@pytest.mark.slow
def test_long_text_redacts_names_across_sentence_chunks() -> None:
    text = (
        "Hi team, quick update on the Henderson account. I spoke with Rachel Adams this morning "
        "and she confirmed the renewal. Tom Becker from finance will send the invoice on Friday. "
        "If anything changes, ping me or Olivia Park. Thanks, Daniel"
    )
    model_directory = Path(__file__).parent / "fixtures" / "model"
    result = Redact(directory=model_directory).redaction(text)

    for name in ("Rachel", "Adams", "Tom", "Becker", "Olivia", "Park", "Daniel"):
        assert name not in result.redacted_text
    assert result.restore(result.redacted_text) == text
    placeholders = [item.placeholder for item in result.items]
    assert len(placeholders) == len(set(placeholders))
