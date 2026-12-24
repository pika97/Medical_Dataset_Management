
import sys
sys.path.insert(0, "/content/Medical_Dataset_Management")

import pytest

from medical_records import (
    add_record,
    search_by_scan_id,
    search_by_patient_id,
    update_record,
    delete_record,
    display_all_records,
    filter_by_scan_type,
    filter_by_prediction
)


@pytest.fixture
def sample_records():
    return {
        "scan_001": {
            "patient": {
                "patient_id": "PAT_001",
                "patient_age": 45
            },
            "scan_type": "Brain MRI",
            "model_result": {
                "prediction": "Healthy",
                "confidence": 0.95
            }
        },
        "scan_002": {
            "patient": {
                "patient_id": "PAT_002",
                "patient_age": 60
            },
            "scan_type": "Chest CT",
            "model_result": {
                "prediction": "Abnormal",
                "confidence": 0.88
            }
        }
    }


def test_add_record(sample_records):
    new_record = {
        "patient": {
            "patient_id": "PAT_003",
            "patient_age": 50
        },
        "scan_type": "Brain MRI",
        "model_result": {
            "prediction": "Healthy",
            "confidence": 0.97
        }
    }

    add_record(sample_records, "scan_003", new_record)

    assert "scan_003" in sample_records


def test_duplicate_scan_id(sample_records):
    with pytest.raises(ValueError):
        add_record(sample_records, "scan_001", sample_records["scan_001"])


def test_search_by_scan_id(sample_records):
    result = search_by_scan_id(sample_records, "scan_001")

    assert result["patient"]["patient_id"] == "PAT_001"


def test_search_by_patient_id(sample_records):
    result = search_by_patient_id(sample_records, "PAT_002")

    assert "scan_002" in result


def test_update_record(sample_records):
    update_record(
        sample_records,
        "scan_001",
        {"patient_age": 46, "confidence": 0.99}
    )

    assert sample_records["scan_001"]["patient"]["patient_age"] == 46
    assert sample_records["scan_001"]["model_result"]["confidence"] == 0.99


def test_invalid_update_does_not_change_record(sample_records):
    with pytest.raises(ValueError):
        update_record(
            sample_records,
            "scan_001",
            {"confidence": 1.5}
        )

    assert sample_records["scan_001"]["model_result"]["confidence"] == 0.95


def test_delete_record(sample_records):
    delete_record(sample_records, "scan_001")

    assert "scan_001" not in sample_records


def test_filter_by_scan_type(sample_records):
    result = filter_by_scan_type(sample_records, "Brain MRI")

    assert "scan_001" in result
    assert "scan_002" not in result


def test_filter_by_prediction(sample_records):
    result = filter_by_prediction(sample_records, "Abnormal")

    assert "scan_002" in result
    assert "scan_001" not in result


def test_display_all_records(sample_records, capsys):
    display_all_records(sample_records)

    output = capsys.readouterr().out

    assert "scan_001" in output
    assert "PAT_001" in output
