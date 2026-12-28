"""Deterministic cross-border transfer assurance evidence gate.

The model structures evidence and escalation. It does not determine legal
compliance, adequacy, or whether a transfer is lawful.
"""
from __future__ import annotations

from typing import Any

MECHANISMS = {"adequacy", "scc", "bcr", "derogation", "none"}
WEIGHTS = {"data_sensitivity": 0.30, "transfer_volume": 0.20, "government_access_exposure": 0.30, "onward_transfer_complexity": 0.20}


def _bool(data: dict[str, Any], key: str) -> bool:
    value = data.get(key)
    if not isinstance(value, bool):
        raise ValueError(f"{key} must be explicitly true or false.")
    return value


def _ordinal(data: dict[str, Any], key: str) -> int:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
        raise ValueError(f"{key} must be an integer from 1 to 5.")
    return value


def assess_transfer(case: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(case, dict):
        raise ValueError("case must be an object.")
    mechanism = case.get("mechanism")
    if not isinstance(mechanism, str) or mechanism not in MECHANISMS:
        raise ValueError(f"mechanism must be one of {', '.join(sorted(MECHANISMS))}.")

    factors = {key: _ordinal(case, key) for key in WEIGHTS}
    risk_score = round(sum(factors[key] * WEIGHTS[key] for key in WEIGHTS) / 5 * 100, 1)
    risk_band = "LOW" if risk_score <= 20 else "MODERATE" if risk_score <= 40 else "HIGH" if risk_score <= 60 else "VERY_HIGH" if risk_score <= 80 else "CRITICAL"

    gaps: list[str] = []
    if mechanism == "none":
        gaps.append("NO_TRANSFER_MECHANISM")
    elif mechanism == "adequacy":
        if not _bool(case, "adequacy_confirmed"):
            gaps.append("ADEQUACY_NOT_CONFIRMED")
        if not _bool(case, "adequacy_scope_matches"):
            gaps.append("ADEQUACY_SCOPE_NOT_CONFIRMED")
    elif mechanism == "scc":
        if not _bool(case, "tia_completed"):
            gaps.append("TRANSFER_IMPACT_ASSESSMENT_MISSING")
        if not _bool(case, "supplementary_measures_effective"):
            gaps.append("SUPPLEMENTARY_MEASURES_NOT_DEMONSTRATED")
    elif mechanism == "bcr":
        if not _bool(case, "bcr_approved"):
            gaps.append("BCR_APPROVAL_NOT_EVIDENCED")
    elif mechanism == "derogation":
        if not _bool(case, "derogation_exceptional"):
            gaps.append("DEROGATION_EXCEPTIONALITY_NOT_EVIDENCED")
        if not _bool(case, "derogation_informed"):
            gaps.append("DATA_SUBJECT_INFORMATION_NOT_EVIDENCED")
        if _bool(case, "repetitive_transfer"):
            gaps.append("DEROGATION_USED_FOR_REPETITIVE_TRANSFER")

    common_controls = (
        "onward_transfer_assessed",
        "processor_chain_assessed",
        "government_access_assessed",
        "access_controls_verified",
        "encryption_at_rest",
        "encryption_in_transit",
        "key_controlled_by_exporter",
    )
    for key in common_controls:
        if not _bool(case, key):
            gaps.append(f"{key.upper()}_NOT_EVIDENCED")

    if "NO_TRANSFER_MECHANISM" in gaps:
        status = "BLOCKED_NO_TRANSFER_MECHANISM"
    elif gaps:
        status = "HOLD_MISSING_EVIDENCE"
    elif risk_score >= 70:
        status = "ESCALATE_HIGH_RISK"
    else:
        status = "READY_FOR_DPO_CONTROLLER_REVIEW"

    return {
        "status": status,
        "mechanism": mechanism,
        "risk_score": risk_score,
        "risk_band": risk_band,
        "factor_scores": factors,
        "weights": dict(WEIGHTS),
        "evidence_gaps": gaps,
        "decision_authority": "Controller/DPO/legal counsel; this model cannot approve a transfer.",
        "limitations": [
            "Risk inputs are ordinal assessments, not calibrated probabilities.",
            "A completed evidence checklist does not establish a valid legal basis or lawful transfer.",
            "Adequacy, SCC, BCR and derogation conditions require current jurisdiction-specific legal review.",
        ],
    }
