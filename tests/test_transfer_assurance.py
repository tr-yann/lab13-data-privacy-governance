import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))
from transfer_assurance import assess_transfer


BASE = {
    "mechanism": "scc",
    "data_sensitivity": 4,
    "transfer_volume": 3,
    "government_access_exposure": 4,
    "onward_transfer_complexity": 3,
    "tia_completed": True,
    "supplementary_measures_effective": True,
    "onward_transfer_assessed": True,
    "processor_chain_assessed": True,
    "government_access_assessed": True,
    "access_controls_verified": True,
    "encryption_at_rest": True,
    "encryption_in_transit": True,
    "key_controlled_by_exporter": True,
}


def test_complete_scc_evidence_routes_to_human_review_not_automatic_approval():
    result = assess_transfer(BASE)
    assert result["status"] == "READY_FOR_DPO_CONTROLLER_REVIEW"
    assert result["evidence_gaps"] == []
    assert result["decision_authority"].startswith("Controller/DPO")


def test_scc_without_tia_or_effective_supplementary_measures_is_held():
    result = assess_transfer({**BASE, "tia_completed": False, "supplementary_measures_effective": False})
    assert result["status"] == "HOLD_MISSING_EVIDENCE"
    assert "TRANSFER_IMPACT_ASSESSMENT_MISSING" in result["evidence_gaps"]
    assert "SUPPLEMENTARY_MEASURES_NOT_DEMONSTRATED" in result["evidence_gaps"]


def test_no_mechanism_blocks_transfer():
    result = assess_transfer({**BASE, "mechanism": "none"})
    assert result["status"] == "BLOCKED_NO_TRANSFER_MECHANISM"


def test_adequacy_requires_confirmation_and_scope():
    result = assess_transfer({
        **BASE, "mechanism": "adequacy",
        "adequacy_confirmed": False, "adequacy_scope_matches": True,
    })
    assert result["status"] == "HOLD_MISSING_EVIDENCE"
    assert "ADEQUACY_NOT_CONFIRMED" in result["evidence_gaps"]


def test_derogation_cannot_be_used_for_repetitive_transfers():
    result = assess_transfer({
        **BASE, "mechanism": "derogation",
        "derogation_exceptional": True, "derogation_informed": True,
        "repetitive_transfer": True,
    })
    assert "DEROGATION_USED_FOR_REPETITIVE_TRANSFER" in result["evidence_gaps"]


def test_high_risk_routes_to_escalation_even_when_checklist_complete():
    high_risk = {
        **BASE, "data_sensitivity": 5, "transfer_volume": 5,
        "government_access_exposure": 5, "onward_transfer_complexity": 5,
    }
    result = assess_transfer(high_risk)
    assert result["status"] == "ESCALATE_HIGH_RISK"
    assert result["risk_score"] == 100.0


def test_missing_common_control_evidence_blocks_readiness():
    result = assess_transfer({**BASE, "key_controlled_by_exporter": False})
    assert result["status"] == "HOLD_MISSING_EVIDENCE"
    assert "KEY_CONTROLLED_BY_EXPORTER_NOT_EVIDENCED" in result["evidence_gaps"]


def test_invalid_boolean_does_not_default_to_false():
    with pytest.raises(ValueError, match="tia_completed"):
        assess_transfer({**BASE, "tia_completed": "yes"})


@pytest.mark.parametrize("value", [True, 0, 6, 2.5, "3"])
def test_ordinal_factors_are_strict(value):
    with pytest.raises(ValueError, match="data_sensitivity"):
        assess_transfer({**BASE, "data_sensitivity": value})
