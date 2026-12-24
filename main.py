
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

from file_manager import load_records, save_records, create_initial_records


FILE_PATH = "/content/Medical_Dataset_Management/scan_records.json"


def main():

    # Load existing records or create the initial dataset.
    records = load_records(FILE_PATH)

    if not records:
        records = create_initial_records()
        save_records(records, FILE_PATH)

    while True:

        print("\n==========================================")
        print("   MEDICAL DATASET MANAGEMENT SYSTEM")
        print("==========================================")
        print("1. Display all scan records")
        print("2. Search scan by ID")
        print("3. Add a new scan record")
        print("4. Search by patient ID")
        print("5. Update a scan record")
        print("6. Delete a scan record")
        print("7. Filter by scan type")
        print("8. Filter by prediction")
        print("9. Save records")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                display_all_records(records)

            elif choice == "2":

                scan_id = input("Enter scan ID: ").strip()

                result = search_by_scan_id(records, scan_id)

                print(result)

            elif choice == "3":

                scan_id = input("Enter scan ID: ").strip()
                patient_id = input("Enter patient ID: ").strip()
                age = int(input("Enter patient age: "))
                scan_type = input("Enter scan type: ").strip()
                prediction = input("Enter prediction: ").strip()
                confidence = float(input("Enter confidence (0-1): "))

                new_record = {
                    "patient": {
                        "patient_id": patient_id,
                        "patient_age": age
                    },
                    "scan_type": scan_type,
                    "model_result": {
                        "prediction": prediction,
                        "confidence": confidence
                    }
                }

                add_record(records, scan_id, new_record)

            elif choice == "4":

                patient_id = input("Enter patient ID: ").strip()

                result = search_by_patient_id(records, patient_id)

                if result:
                    for scan_id, record in result.items():
                        print(f"\nScan ID: {scan_id}")
                        print(record)
                else:
                    print("No records found for this patient.")

            elif choice == "5":

                scan_id = input("Enter scan ID to update: ").strip()

                print("\nLeave fields blank to keep existing values.")

                updates = {}

                patient_id = input("New patient ID: ").strip()
                age = input("New patient age: ").strip()
                scan_type = input("New scan type: ").strip()
                prediction = input("New prediction: ").strip()
                confidence = input("New confidence (0-1): ").strip()

                if patient_id:
                    updates["patient_id"] = patient_id

                if age:
                    updates["patient_age"] = int(age)

                if scan_type:
                    updates["scan_type"] = scan_type

                if prediction:
                    updates["prediction"] = prediction

                if confidence:
                    updates["confidence"] = float(confidence)

                if updates:
                    update_record(records, scan_id, updates)
                else:
                    print("No changes provided.")

            elif choice == "6":

                scan_id = input("Enter scan ID to delete: ").strip()

                delete_record(records, scan_id)

            elif choice == "7":

                scan_type = input("Enter scan type: ").strip()

                result = filter_by_scan_type(records, scan_type)

                if result:
                    display_all_records(result)
                else:
                    print("No matching scan records found.")

            elif choice == "8":

                prediction = input("Enter prediction: ").strip()

                result = filter_by_prediction(records, prediction)

                if result:
                    display_all_records(result)
                else:
                    print("No matching predictions found.")

            elif choice == "9":

                save_records(records, FILE_PATH)

            elif choice == "10":

                save_records(records, FILE_PATH)

                print("Exiting application. Goodbye!")

                break

            else:

                print("Invalid menu choice. Enter a number from 1 to 10.")

        except ValueError as error:

            print(f"Invalid input: {error}")

        except KeyError as error:

            print(f"Record error: {error}")

        except Exception as error:

            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
