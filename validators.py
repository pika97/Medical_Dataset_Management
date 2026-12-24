
def validate_scan_id(scan_id):
    if not isinstance(scan_id, str) or not scan_id.strip():
        raise ValueError("Scan ID cannot be empty.")
    return True


def validate_patient_id(patient_id):
    if not isinstance(patient_id, str) or not patient_id.strip():
        raise ValueError("Patient ID cannot be empty.")
    return True


def validate_age(age):
    if not isinstance(age, int) or isinstance(age, bool):
        raise ValueError("Age must be an integer.")

    if age < 1 or age > 120:
        raise ValueError("Age must be between 1 and 120.")

    return True


def validate_confidence(confidence):
    if not isinstance(confidence, (int, float)) or isinstance(confidence, bool):
        raise ValueError("Confidence must be a number.")

    if not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1.")

    return True


def validate_scan_type(scan_type):
    if not isinstance(scan_type, str) or not scan_type.strip():
        raise ValueError("Scan type cannot be empty.")

    return True


def validate_prediction(prediction):
    if not isinstance(prediction, str) or not prediction.strip():
        raise ValueError("Prediction cannot be empty.")

    return True
