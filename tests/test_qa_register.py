#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests Phase C5 — QA Register (registre de corrections).
Style pytest. Exécutable avec `python` directement.
"""

import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import validate  # noqa: E402


def _write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def _make_register(corrections):
    return {
        "$schema": "schemas/qa_register.schema.json",
        "kind": "eduai-qa-register",
        "version": 1,
        "slug": "test-01",
        "lessonId": "TEST-01",
        "generatedAt": "2026-12-17T18:00:00",
        "corrections": corrections,
    }


# =====================================================================
# Test : registre valide avec corrections variées
# =====================================================================

def test_qa_register_valid():
    """Un registre avec corrections variées est valide."""
    corrections = [
        {
            "id": "C01",
            "passNumber": 1,
            "sceneId": "S01",
            "severity": "high",
            "status": "open",
            "description": "Fait F01 non sourcé dans lesson.json",
            "reReviewRequired": True,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
        {
            "id": "C02",
            "passNumber": 2,
            "sceneId": "S05",
            "severity": "medium",
            "status": "fixed",
            "description": "Transition fade/fade sans justification",
            "reReviewRequired": False,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
        {
            "id": "C03",
            "passNumber": 3,
            "sceneId": "S08",
            "severity": "low",
            "status": "open",
            "description": "Texte écran > 12 mots",
            "reReviewRequired": False,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
    ]
    register = _make_register(corrections)
    rep = validate.Report("qa_register")
    validate.check_qa_register(register, "test", rep, {})
    assert rep.ok, f"Registre valide ne doit pas générer d'erreur : {rep.fails}"
    print("  PASS test_qa_register_valid")


# =====================================================================
# Test : correction de haute gravité sans reReviewRequired → échec
# =====================================================================

def test_qa_register_high_severity_requires_review():
    """Une correction de haute gravité sans reReviewRequired → échec."""
    corrections = [
        {
            "id": "C01",
            "passNumber": 1,
            "sceneId": "S01",
            "severity": "high",
            "status": "open",
            "description": "Fait scientifique erroné",
            "reReviewRequired": False,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
    ]
    register = _make_register(corrections)
    rep = validate.Report("qa_register")
    validate.check_qa_register(register, "test", rep, {})
    assert any("reReviewRequired=true" in f for f in rep.fails), (
        f"Une correction de haute gravité sans reReviewRequired doit échouer : {rep.fails}")
    print("  PASS test_qa_register_high_severity_requires_review")


# =====================================================================
# Test : IDs dupliqués → échec
# =====================================================================

def test_qa_register_duplicate_ids():
    """Des IDs de correction dupliqués → échec."""
    corrections = [
        {
            "id": "C01",
            "passNumber": 1,
            "sceneId": "S01",
            "severity": "low",
            "status": "open",
            "description": "Première correction",
            "reReviewRequired": False,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
        {
            "id": "C01",
            "passNumber": 2,
            "sceneId": "S02",
            "severity": "low",
            "status": "open",
            "description": "Deuxième correction avec même ID",
            "reReviewRequired": False,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
    ]
    register = _make_register(corrections)
    rep = validate.Report("qa_register")
    validate.check_qa_register(register, "test", rep, {})
    assert any("dupliqués" in f for f in rep.fails), (
        f"Des IDs dupliqués doivent échouer : {rep.fails}")
    print("  PASS test_qa_register_duplicate_ids")


# =====================================================================
# Test : passNumber invalide → échec
# =====================================================================

def test_qa_register_invalid_pass_number():
    """Un passNumber invalide (4) → échec."""
    corrections = [
        {
            "id": "C01",
            "passNumber": 4,
            "sceneId": "S01",
            "severity": "low",
            "status": "open",
            "description": "Test",
            "reReviewRequired": False,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
    ]
    register = _make_register(corrections)
    rep = validate.Report("qa_register")
    validate.check_qa_register(register, "test", rep, {})
    assert any("passNumber invalide" in f for f in rep.fails), (
        f"Un passNumber invalide doit échouer : {rep.fails}")
    print("  PASS test_qa_register_invalid_pass_number")


# =====================================================================
# Test : reReviewRequired=true sans reReviewedBy → avertissement
# =====================================================================

def test_qa_register_review_required_without_reviewer():
    """reReviewRequired=true sans reReviewedBy → avertissement."""
    corrections = [
        {
            "id": "C01",
            "passNumber": 1,
            "sceneId": "S01",
            "severity": "medium",
            "status": "open",
            "description": "Test",
            "reReviewRequired": True,
            "reReviewedBy": "",
            "reReviewedAt": "",
        },
    ]
    register = _make_register(corrections)
    rep = validate.Report("qa_register")
    validate.check_qa_register(register, "test", rep, {})
    assert any("reReviewRequired=true mais pas de reReviewedBy" in w for w in rep.warns), (
        f"reReviewRequired sans reReviewedBy doit avertir : {rep.warns}")
    print("  PASS test_qa_register_review_required_without_reviewer")


if __name__ == "__main__":
    tests = [
        test_qa_register_valid,
        test_qa_register_high_severity_requires_review,
        test_qa_register_duplicate_ids,
        test_qa_register_invalid_pass_number,
        test_qa_register_review_required_without_reviewer,
    ]
    failed = 0
    for t in tests:
        try:
            t()
        except AssertionError as e:
            print(f"  FAIL {t.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ERROR {t.__name__}: {e}")
            failed += 1
    print()
    print("=" * 60)
    print(f"RÉSULTAT C5 QA Register : {len(tests) - failed}/{len(tests)} tests passés")
    print("=" * 60)
    sys.exit(1 if failed else 0)
