
# Medical Dataset Management System

A Python-based application for managing synthetic medical imaging records. 
The project demonstrates modular programming, object-oriented programming concepts, 
input validation, JSON data storage, exception handling and automated testing.

## Project Overview

The Medical Dataset Management System allows users to manage medical imaging 
metadata and example AI model predictions through a command-line interface.

It uses synthetic records representing different imaging modalities, including 
MRI, CT and PET-CT.

## Features

- Display all medical imaging records
- Add new scan records
- Search records by scan ID
- Search records by patient ID
- Update existing records
- Delete records
- Filter records by scan type
- Filter records by AI prediction
- Validate user inputs
- Store and retrieve records using JSON
- Handle invalid inputs and missing records
- Automated testing using pytest

## Project Structure

Medical_Dataset_Management/
│
├── main.py
├── validators.py
├── medical_records.py
├── file_manager.py
├── scan_records.json
├── requirements.txt
├── README.md
│
└── tests/
    ├── test_validators.py
    └── test_medical_records.py

## Technologies Used

- Python 3
- JSON
- pathlib
- pytest
- Google Colab

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
