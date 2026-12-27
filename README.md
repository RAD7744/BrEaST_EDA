# BrEaST Ultrasound Dataset – Exploratory Data Analysis

## 1. Project Overview

This project performs Exploratory Data Analysis (EDA) on the BrEaST-Lesions-USG clinical dataset.

The objective is to understand the dataset structure, assess data quality, explore patient demographics and investigate patterns between ultrasound features and lesion classification.

This is an educational and exploratory project using Python.

## 2. Dataset

**Dataset:** BrEaST-Lesions-USG Clinical Dataset

- Total records: 256
- Total columns: 21
- Target variable explored: Classification (Benign, Malignant, Normal)
- Data includes patient age, ultrasound characteristics, BI-RADS assessments, diagnosis and image-related information.

The original dataset is stored locally and is not uploaded to this repository.

**Dataset source:** https://www.cancerimagingarchive.net/collection/breast-lesions-usg/?utm_source=chatgpt.com

## 3. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- VS Code
- Git and GitHub

## 4. Project Structure

```text
BrEaST_EDA/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_dataset_understanding.ipynb
│
├── images/
├── reports/
├── references/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. EDA Workflow

The following steps were performed:

1. Dataset loading and initial inspection.
2. Understanding dataset dimensions, columns and data types.
3. Missing-value analysis and data cleaning.
4. Duplicate-record checks.
5. Descriptive statistical analysis.
6. Univariate analysis of patient age, classification and BI-RADS.
7. Bivariate analysis of ultrasound features against lesion classification.
8. Numerical correlation analysis.
9. Data visualisation and interpretation.
10. Documentation of findings and limitations.

## 6. Key Findings

- Benign cases: 154 (60.2%).
- Malignant cases: 98 (38.3%).
- Normal cases: 4 (1.6%).
- Mean patient age: 53.47 years.
- Age information was available for 214 records.
- Irregular shapes and certain margin characteristics showed greater malignant representation in the dataset.
- BI-RADS 4c and 5 showed higher malignant representation.

These are descriptive observations from the dataset, not independent diagnostic conclusions.

## 7. Data Quality

- 42 missing values in Age.
- 4 missing values in Mask_tumor_filename.
- 249 missing values in Mask_other_filename.
- No fully duplicated records.
- Invalid age entries were converted to missing values.

## 8. Limitations

- The dataset contains 256 records.
- Some columns contain substantial missing information.
- Observed patterns do not establish causation.
- Findings cannot automatically be generalised to the wider patient population.
- This project is exploratory analysis and does not develop or validate a diagnostic model.

## 9. Future Scope

Further work could explore ultrasound image characteristics alongside the clinical metadata and investigate relationships between imaging features and lesion classification.

## 10. Disclaimer

This project is intended for educational and exploratory research purposes only. It is not intended for clinical diagnosis or medical decision-making.
