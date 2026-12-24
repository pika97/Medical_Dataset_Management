
from validators import (
    validate_scan_id,
    validate_patient_id,
    validate_age,
    validate_confidence,
    validate_scan_type,
    validate_prediction
)


def add_record(records, scan_id, record):
    validate_scan_id(scan_id)

    if scan_id in records:
        raise ValueError("Scan ID already exists.")

    # Validate the complete record before adding it.
    validate_patient_id(record["patient"]["patient_id"])
    validate_age(record["patient"]["patient_age"])
    validate_scan_type(record["scan_type"])
    validate_prediction(record["model_result"]["prediction"])
    validate_confidence(record["model_result"]["confidence"])

    records[scan_id] = record
    print("Record added successfully!")
    return True


def search_by_scan_id(records, scan_id):
    validate_scan_id(scan_id)

    if scan_id not in records:
        raise KeyError(f"Scan ID {scan_id} not found.")

    return records[scan_id]


def search_by_patient_id(records, patient_id):
    validate_patient_id(patient_id)

    return {
        scan_id: record
        for scan_id, record in records.items()
        if record["patient"]["patient_id"] == patient_id
    }


def update_record(records, scan_id, updates):
    validate_scan_id(scan_id)

    if scan_id not in records:
        raise KeyError(f"Scan ID {scan_id} not found.")

    allowed_fields = {
        "patient_id",
        "patient_age",
        "scan_type",
        "prediction",
        "confidence"
    }

    unknown_fields = set(updates) - allowed_fields

    if unknown_fields:
        raise ValueError(f"Unknown update fields: {unknown_fields}")

    # Create a copy so invalid updates cannot partially change the record.
    updated = {
        "patient": records[scan_id]["patient"].copy(),
        "scan_type": records[scan_id]["scan_type"],
        "model_result": records[scan_id]["model_result"].copy()
    }

    if "patient_id" in updates:
        validate_patient_id(updates["patient_id"])
        updated["patient"]["patient_id"] = updates["patient_id"]

    if "patient_age" in updates:
        validate_age(updates["patient_age"])
        updated["patient"]["patient_age"] = updates["patient_age"]

    if "scan_type" in updates:
        validate_scan_type(updates["scan_type"])
        updated["scan_type"] = updates["scan_type"]

    if "prediction" in updates:
        validate_prediction(updates["prediction"])
        updated["model_result"]["prediction"] = updates["prediction"]

    if "confidence" in updates:
        validate_confidence(updates["confidence"])
        updated["model_result"]["confidence"] = updates["confidence"]

    records[scan_id] = updated

    print("Record updated successfully!")
    return True


def delete_record(records, scan_id):
    validate_scan_id(scan_id)

    if scan_id not in records:
        raise KeyError(f"Scan ID {scan_id} not found.")

    del records[scan_id]

    print("Record deleted successfully!")
    return True


def display_all_records(records):
    if not records:
        print("No scan records available.")
        return

    for scan_id, record in records.items():
        print(f"\nScan ID: {scan_id}")
        print(f"Patient ID: {record['patient']['patient_id']}")
        print(f"Patient Age: {record['patient']['patient_age']}")
        print(f"Scan Type: {record['scan_type']}")
        print(f"Prediction: {record['model_result']['prediction']}")
        print(f"Confidence: {record['model_result']['confidence']}")


def filter_by_scan_type(records, scan_type):
    validate_scan_type(scan_type)

    return {
        scan_id: record
        for scan_id, record in records.items()
        if record["scan_type"].lower() == scan_type.lower()
    }


def filter_by_prediction(records, prediction):
    validate_prediction(prediction)

    return {
        scan_id: record
        for scan_id, record in records.items()
        if record["model_result"]["prediction"].lower() == prediction.lower()
    }
