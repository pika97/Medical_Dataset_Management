
import sys
sys.path.insert(0, "/content/Medical_Dataset_Management")

import pytest

from validators import (
    validate_scan_id,
    validate_patient_id,
    validate_age,
    validate_confidence,
    validate_scan_type,
    validate_prediction
)


def test_valid_scan_id():
    assert validate_scan_id("scan_001") is True


def test_invalid_scan_id():
    with pytest.raises(ValueError):
        validate_scan_id("")


def test_valid_patient_id():
    assert validate_patient_id("PAT_001") is True


def test_invalid_patient_id():
    with pytest.raises(ValueError):
        validate_patient_id("")


def test_valid_age():
    assert validate_age(45) is True


def test_invalid_age():
    with pytest.raises(ValueError):
        validate_age(150)


def test_valid_confidence():
    assert validate_confidence(0.95) is True


def test_invalid_confidence():
    with pytest.raises(ValueError):
        validate_confidence(1.5)


def test_valid_scan_type():
    assert validate_scan_type("Brain MRI") is True


def test_invalid_scan_type():
    with pytest.raises(ValueError):
        validate_scan_type("")


def test_valid_prediction():
    assert validate_prediction("Healthy") is True


def test_invalid_prediction():
    with pytest.raises(ValueError):
        validate_prediction("")
