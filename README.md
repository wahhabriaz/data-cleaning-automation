# Python Pandas CSV Cleaning for Data Analysis

A reusable CSV cleaning utility built with Python and pandas.  
This project transforms a basic data-cleaning script into a structured, configurable, and production-ready pipeline.

---

## 🚀 Features

- Dynamic input/output file handling
- Command-line interface (CLI)
- Safe column removal (only if present)
- Row cleanup handling
- Question label mapping (config-driven)
- Missing value handling
- Duplicate row removal (optional)
- Export to TXT and CSV formats
- JSON summary report generation
- Logging for traceability
- Modular and maintainable code structure

---

## 📁 Project Structure

Python-Pandas-CSV-Cleaning-for-Data-Analysis/
│
├── data/
│ └── data.csv
├── output/
│ ├── cleaned_output.txt
│ ├── cleaned_output.csv
│ └── cleaned_output.json
├── config.py
├── data_cleaning_automation.py
├── requirements.txt
└── README.md

---

## ⚙️ Setup

### 1. Clone repository

git clone <your-repo-url>
cd Python-Pandas-CSV-Cleaning-for-Data-Analysis

---

### 2. Create virtual environment

python -m venv .venv

#### Windows

.venv\Scripts\activate

#### Mac/Linux

source .venv/bin/activate

---

### 3. Install dependencies

pip install pandas numpy

(Optional)
pip freeze > requirements.txt

---

## ▶️ Usage

### Basic run

python data_cleaning_automation.py

---

### Custom input/output

python data_cleaning_automation.py --input data/data.csv --output output/cleaned_output.txt

---

### With duplicate removal

python data_cleaning_automation.py --remove-duplicates

---

### Full example

python data_cleaning_automation.py --input data/data.csv --output output/cleaned_output.txt --remove-duplicates

---

## 📊 Output Files

After running, the following files are generated:

- cleaned_output.txt → semicolon-delimited cleaned data
- cleaned_output.csv → standard CSV format
- cleaned_output.json → summary report

---

## 📄 Example Report (JSON)

{
"rows_before": 100,
"rows_after": 95,
"columns_before": 40,
"columns_after": 20,
"dropped_columns": ["StartDate", "EndDate"],
"duplicates_removed": 5,
"missing_values_after_cleaning": 0,
"output_file": "output/cleaned_output.txt"
}

---

## 🧠 How It Works

1. Load CSV file
2. Drop unnecessary columns
3. Remove unwanted rows
4. Replace question labels
5. Fill missing values
6. Remove duplicates (optional)
7. Export cleaned data
8. Generate summary report

---

## 🔧 Configuration

All cleaning rules are stored in config.py:

- COLUMNS_TO_DROP
- QUESTION_LABELS

You can modify these to adapt the tool for different datasets.

---

## 🧪 Testing (optional)

If you add tests later:

pip install pytest
pytest

---

## 💡 Use Case

Originally designed for survey-based datasets, but extended to:

- Data preprocessing pipelines
- CSV normalization tasks
- Analytics-ready dataset preparation

---

## 📌 Notes

- The script safely handles missing columns
- Works with real-world messy data
- Designed to be extended further (batch processing, JSON configs, etc.)

---

## 👨‍💻 Author

Extended and productionized by Ahmed  
From a basic script into a reusable data-cleaning pipeline.

---

## 📜 License

This project builds upon an open-source script and extends it with additional features and improvements.
