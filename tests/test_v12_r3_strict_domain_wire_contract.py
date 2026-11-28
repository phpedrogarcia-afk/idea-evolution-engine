"""R3: provider-neutral strict domain vocabulary at the first-pass wire boundary."""

import copy
import json

import pytest
from pydantic import ValidationError

from src.idea_evolution.artifacts.evolution_artifact import (
    IntentImportance,
    IntentOriginType,
    IntentTreatmentStatus,
)
from src.idea_evolution.domain.early_epistemic_gate import (
    FirstPassIntentImportance,
    FirstPassIntentOriginType,
    FirstPassIntentTreatmentStatus,
    LeanFirstPassOutput,
)
from src.idea_evolution.providers.cerebras import (
    MAX_SCHEMA_CHARS,
    validate_cerebras_strict_schema_compatibility,
)
from src.idea_evolution.providers.native import to_strict_json_schema
from tests.test_v12_m2_strong_first_pass import FIOBASE_IDEA, fiobase_response


VOCABULARIES = (
    ("importance", FirstPassIntentImportance, IntentImportance),
    ("origin_type", FirstPassIntentOriginType, IntentOriginType),
    ("status", FirstPassIntentTreatmentStatus, IntentTreatmentStatus),
)


@pytest.mark.parametrize("field,wire_enum,artifact_enum", VOCABULARIES)
def test_first_pass_schema_exposes_existing_closed_vocabulary(field, wire_enum, artifact_enum):
    schema = LeanFirstPassOutput.model_json_schema()
    prop = schema["$defs"]["FirstPassIntentItem"]["properties"][field]
    expected = [item.value for item in wire_enum]
    assert prop["enum"] == expected
    assert expected == [item.value for item in artifact_enum]


@pytest.mark.parametrize(
    "field,value",
    [
        ("importance", "high"),
        ("importance", "Alta"),
        ("status", "captured"),
        ("status", "ACTIVE"),
        ("origin_type", "user_explicit"),
        ("origin_type", "MODEL_HYPOTHESIS"),
    ],
)
def test_observed_and_alias_values_are_rejected_without_normalization(field, value):
    payload = fiobase_response()
    payload["intent_ledger"][0][field] = value
    original = copy.deepcopy(payload)
    with pytest.raises(ValidationError):
        LeanFirstPassOutput.model_validate(payload)
    assert payload == original


def test_canonical_values_parse_and_keep_m2_semantics():
    payload = fiobase_response()
    result = LeanFirstPassOutput.model_validate(payload)
    result.validate_strong_maturation(FIOBASE_IDEA)
    first = result.intent_ledger[0]
    assert first.importance is FirstPassIntentImportance.CORE_INTENT
    assert first.origin_type is FirstPassIntentOriginType.USER_EXPLICIT
    assert first.status is FirstPassIntentTreatmentStatus.PRESERVED
    assert first.source_quote in FIOBASE_IDEA


def test_strict_provider_schema_preserves_enum_constraints_and_transport_limits():
    schema = to_strict_json_schema(LeanFirstPassOutput)
    compatible, errors = validate_cerebras_strict_schema_compatibility(schema)
    serialized = json.dumps(schema, separators=(",", ":"))
    assert compatible is True, errors
    assert len(serialized) <= MAX_SCHEMA_CHARS

    intent = schema["$defs"]["FirstPassIntentItem"]
    assert intent["additionalProperties"] is False
    assert set(intent["required"]) == set(intent["properties"])
    props = intent["properties"]
    assert props["importance"]["enum"] == [item.value for item in FirstPassIntentImportance]
    assert props["origin_type"]["enum"] == [item.value for item in FirstPassIntentOriginType]
    assert props["status"]["enum"] == [item.value for item in FirstPassIntentTreatmentStatus]


def test_wire_remains_provider_neutral_and_does_not_add_semantic_aliases():
    schema_text = json.dumps(LeanFirstPassOutput.model_json_schema(), ensure_ascii=False)
    for forbidden in ("high", "captured", "Alta", "ACTIVE", "Preservado"):
        assert forbidden not in schema_text
