
import json
from pathlib import Path


def load_records(file_path):
    path = Path(file_path)

    if not path.exists() or path.stat().st_size == 0:
        return {}

    try:
        with path.open("r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, dict):
            raise ValueError("JSON data must contain a dictionary of scan records.")

        return records

    except json.JSONDecodeError as error:
        raise ValueError("The JSON file contains invalid data.") from error


def save_records(records, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    print("Records saved successfully!")
    return True


def create_initial_records():
    return {
        "scan_1": {
            "patient": {"patient_id": "PAT_001", "patient_age": 6},
            "scan_type": "Bone MRI",
            "model_result": {"prediction": "Healthy", "confidence": 0.98}
        },

        "scan_2": {
            "patient": {"patient_id": "PAT_002", "patient_age": 46},
            "scan_type": "Brain MRI",
            "model_result": {"prediction": "Healthy", "confidence": 0.98}
        },

        "scan_3": {
            "patient": {"patient_id": "PAT_003", "patient_age": 56},
            "scan_type": "Bone MRI",
            "model_result": {"prediction": "No fracture", "confidence": 0.96}
        },

        "scan_4": {
            "patient": {"patient_id": "PAT_004", "patient_age": 88},
            "scan_type": "Brain PET CT",
            "model_result": {"prediction": "Alzheimers", "confidence": 0.92}
        }
    }
