# 📊 CSV Data Cleaning Automation (Pandas)

A structured and reusable data-cleaning pipeline built with Python and pandas.
Originally based on a simple script, this project was extended into a configurable and production-ready CLI tool.

---

## 🚀 What This Solves

Raw CSV datasets (especially survey exports) are messy:

- Unnecessary metadata columns
- Missing values
- Duplicate rows
- Inconsistent headers
- Hard-to-read structure

This tool standardizes and cleans them into analysis-ready format.

---

## ⚙️ Features

- CLI-based execution (`--input`, `--output`)
- Safe column removal (only if present)
- Row-level cleanup
- Config-driven question label mapping
- Missing value normalization
- Optional duplicate removal
- Multi-format export (TXT + CSV)
- JSON summary report
- Logging for traceability
- Modular architecture (easy to extend)

---

## 🧱 Project Structure

```
.
├── data/                  # Input CSV files
├── output/                # Cleaned outputs + reports
├── config.py             # Cleaning rules (columns + mappings)
├── data_cleaning_automation.py
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

### 1. Setup

```bash
python -m venv .venv
```

**Windows**

```bash
.venv\Scripts\activate
```

**Mac/Linux**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install pandas numpy
```

---

### 2. Run Cleaning

```bash
python data_cleaning_automation.py
```

---

### 3. Custom Input / Output

```bash
python data_cleaning_automation.py \
  --input data/data.csv \
  --output output/cleaned_output.txt
```

---

### 4. Enable Duplicate Removal

```bash
python data_cleaning_automation.py --remove-duplicates
```

---

## 📊 Output

After execution:

| File                  | Description                         |
| --------------------- | ----------------------------------- |
| `cleaned_output.txt`  | Semicolon-delimited cleaned dataset |
| `cleaned_output.csv`  | Standard CSV version                |
| `cleaned_output.json` | Cleaning summary report             |

---

## 📄 Example Report

```json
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
```

---

## 🧠 Pipeline Overview

```
Load CSV
   ↓
Drop unused columns
   ↓
Remove unwanted rows
   ↓
Apply question label mapping
   ↓
Fill missing values
   ↓
Remove duplicates (optional)
   ↓
Export cleaned data
   ↓
Generate summary report
```

---

## 🔧 Configuration

All transformation logic is externalized in `config.py`:

- `COLUMNS_TO_DROP`
- `QUESTION_LABELS`

This allows reuse across different datasets without changing core code.

---

## 💡 Real-World Use Cases

- Survey data preprocessing
- Analytics pipeline preparation
- Data normalization before ML models
- Cleaning exported CRM / form data

---

## 🛠️ Future Improvements

- Batch processing for multiple files
- JSON/YAML-based dynamic cleaning rules
- Data profiling dashboard
- Schema validation layer

---

## 👨‍💻 Author

Wahhabriaz
Focused on building production-grade data and AI pipelines.

---

## 📌 Note

This project extends an existing open-source script into a more structured and reusable system with additional features and improvements.
