import pytest
from pydantic import ValidationError

from app.cv_schemas import CVData, TailoredCV, TailoredEntry, TracedText


def test_minimal_cv_is_valid():
    cv = CVData.model_validate({"language": "es", "full_name": "Ana Pérez"})
    assert cv.experience == []
    assert cv.contact == []


def test_cv_rejects_unknown_language():
    with pytest.raises(ValidationError):
        CVData.model_validate({"language": "fr", "full_name": "Ana Pérez"})


def test_traced_text_requires_at_least_one_source():
    with pytest.raises(ValidationError):
        TracedText.model_validate({"text": "Automaticé reportes", "sources": []})


def test_tailored_entry_rejects_negative_ref():
    with pytest.raises(ValidationError):
        TailoredCV.model_validate({"experience": [{"ref": -1, "bullets": []}]})


def test_tailored_entry_has_no_fields_for_facts():
    # Role, company and dates are copied from CVData by code; the AI has nowhere to write them.
    assert set(TailoredEntry.model_fields) == {"ref", "bullets"}


def test_gap_kind_is_restricted():
    with pytest.raises(ValidationError):
        TailoredCV.model_validate(
            {"gaps": [{"requirement": "Angular", "posting_source": "Angular.", "kind": "maybe"}]}
        )