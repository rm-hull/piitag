"""Tests for Phase 6 token windowing."""

import numpy as np
import pytest

from piitag._assets import resolve_assets
from piitag._pipeline import Span
from piitag._tokenizer import Token
from piitag._utf16 import UTF16Text
from piitag.model import Item, Label, Options, Redact, ml_spans, reconstruct_offsets


class FakeHead:
    def run(self, input_ids: np.ndarray, attention_mask: np.ndarray) -> np.ndarray:
        del input_ids, attention_mask
        logits = np.zeros((1, 256, 2), dtype=np.float32)
        logits[:, :, 0] = 4
        logits[:, 2, 1] = 8
        return logits


class FakeTokenizer:
    bos_id = 10
    eos_id = 11

    def tokenize(self, text: str) -> list[Token]:
        del text
        return [
            Token(1, ("\u2581", "a")),
            Token(2, ("b",)),
        ]


def test_reconstruct_offsets_uses_utf16_units() -> None:
    tokens = [
        Token(1, ("\u2581", "😀")),
        Token(2, ("x",)),
    ]

    assert reconstruct_offsets(UTF16Text("😀 x"), tokens) == [(0, 2), (3, 4)]


def test_ml_spans_runs_a_window_and_decodes_bioes() -> None:
    assert ml_spans(
        "a b", FakeTokenizer(), FakeHead(), {0: "O", 1: "S-EMAIL"}, 0.6
    ) == [Span(2, 3, "EMAIL", 1.0)]


def test_ml_spans_shifts_chunk_offsets_to_the_full_text() -> None:
    class RecordingTokenizer(FakeTokenizer):
        def __init__(self) -> None:
            self.seen: list[str] = []

        def tokenize(self, text: str) -> list[Token]:
            self.seen.append(text)
            return super().tokenize(text)

    tokenizer = RecordingTokenizer()
    sentence = "a b."
    text = " ".join([sentence] * 60)
    spans = ml_spans(text, tokenizer, FakeHead(), {0: "O", 1: "S-GIVEN_NAME"}, 0.5)

    assert len(tokenizer.seen) > 1
    assert all(len(UTF16Text(chunk)) <= 150 for chunk in tokenizer.seen)
    assert spans[0].start == 2
    assert spans[-1].start > 150


def test_public_redaction_uses_utf16_ranges_and_restores_placeholders() -> None:
    redactor = Redact(directory="unused")
    redactor._spans = lambda text, minimum_confidence: [  # type: ignore[method-assign]
        Span(0, 2, "EMAIL", 1.0),
        Span(3, 8, "EMAIL", 0.8),
    ]

    result = redactor.redaction("😀 alice", Options(labels=frozenset({Label.EMAIL})))

    assert result.redacted_text == "[EMAIL_1] [EMAIL_2]"
    assert result.items == [
        Item(Label.EMAIL, "😀", "[EMAIL_1]", 1.0, 0, 2),
        Item(Label.EMAIL, "alice", "[EMAIL_2]", 0.8, 3, 8),
    ]
    assert result.restore("x [EMAIL_2] then [EMAIL_1]") == "x alice then 😀"


def test_label_display_names_and_options_are_stable() -> None:
    assert Label.DRIVERS_LICENSE.display_name == "Driver's license"
    assert Label.ORG not in Label.default_enabled()
    assert Options(float("nan")).minimum_confidence == 0.6
    assert Options(4).minimum_confidence == 1.0


def test_asset_resolution_uses_a_complete_local_directory(tmp_path) -> None:
    for filename in ("redact_tokenizer.bin", "labels.json", "redact.tflite"):
        (tmp_path / filename).touch()

    assets = resolve_assets(tmp_path)

    assert assets.tokenizer == tmp_path / "redact_tokenizer.bin"
    assert assets.labels == tmp_path / "labels.json"
    assert assets.tflite == tmp_path / "redact.tflite"


def test_asset_resolution_reports_missing_local_files(tmp_path) -> None:
    (tmp_path / "labels.json").touch()

    with pytest.raises(FileNotFoundError, match="redact_tokenizer.bin"):
        resolve_assets(tmp_path)
