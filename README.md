# Python Programming Practical Assignment

**Name:** Ansh Tiwari  
**Roll Number / ERP ID:** RU-25-10235  
**Course:** B.Tech CSE (AI & ML) — Rungta International Skills University  
**Assessment:** 10 Marks (2 programs per unit × 5 units)

## Attempted Questions

| Unit | Topic | Questions Attempted | Key Files |
| :--- | :--- | :--- | :--- |
| **Unit 1** | Python Fundamentals, Strings & Tuples | **1.1, 1.2** | `q1_1_number_theory_suite.py`, `q1_2_text_forensics_password_auditor.py`, outputs |
| **Unit 2** | Python Collections, Modules & Functions | **2.1, 2.3** | `billing_utils.py`, `q2_1_retail_inventory_billing.py`, `q2_3_scientific_calculator_logger.py`, outputs |
| **Unit 3** | Object-Oriented Programming in Python | **3.1, 3.2** | `q3_1_banking_application.py`, `q3_2_employee_payroll.py`, outputs |
| **Unit 4** | File Handling & Introduction to NumPy | **4.1, 4.3** | `q4_1_log_analyzer.py`, `server.log`, `report.txt`, `audit.txt`, `q4_3_numpy_sales_matrix.py`, outputs |
| **Unit 5** | Data Manipulation & Visualization (Pandas & Matplotlib) | **5.2, 5.3** | `q5_2_student_performance_charts.py`, `student_scores.csv`, `bar_chart.png`, `pie_chart.png`, `histogram.png`, `q5_3_business_dashboard.py`, `dashboard.png`, outputs |

## Repository Structure

```text
Python-Practical-AnshTiwari-RU-25-10235/
├── README.md
├── .gitignore
├── Unit_1/
│   ├── q1_1_number_theory_suite.py
│   ├── output_q1_1.txt
│   ├── q1_2_text_forensics_password_auditor.py
│   └── output_q1_2.txt
├── Unit_2/
│   ├── billing_utils.py
│   ├── q2_1_retail_inventory_billing.py
│   ├── output_q2_1.txt
│   ├── q2_3_scientific_calculator_logger.py
│   └── output_q2_3.txt
├── Unit_3/
│   ├── q3_1_banking_application.py
│   ├── output_q3_1.txt
│   ├── q3_2_employee_payroll.py
│   └── output_q3_2.txt
├── Unit_4/
│   ├── q4_1_log_analyzer.py
│   ├── server.log
│   ├── report.txt
│   ├── audit.txt
│   ├── output_q4_1.txt
│   ├── q4_3_numpy_sales_matrix.py
│   └── output_q4_3.txt
└── Unit_5/
    ├── q5_2_student_performance_charts.py
    ├── student_scores.csv
    ├── bar_chart.png
    ├── pie_chart.png
    ├── histogram.png
    ├── output_q5_2.txt
    ├── q5_3_business_dashboard.py
    ├── dashboard.png
    └── output_q5_3.txt
```

## How to Run

1. **Units 1–3:** Standard Python 3 (no external packages needed). Run any script from its unit folder:
   ```bash
   cd Unit_2
   python3 q2_1_retail_inventory_billing.py
   ```
2. **Units 4–5:** Install required data libraries if not already present:
   ```bash
   pip install numpy pandas matplotlib
   ```
   Then run each script inside its respective folder to regenerate logs, CSVs, and charts.

## Notes
- In **Q1.2**, sentence counting uses boundary-aware punctuation splitting so email domains (e.g., `johndoe@gmail.com`) are not split as sentences, and masking preserves trailing punctuation.
- In **Q3.1**, `BankAccount.transfer()` logs a single `TRANSFER-OUT` / `TRANSFER-IN` entry per account without duplicate `WITHDRAW` / `DEPOSIT` entries.
- In **Q4.3**, both `Argmax` best-day index and outlier positions use consistent **1-based** day numbering.
- In **Q5.2** and **Q5.3**, all charts are exported as crisp high-DPI `.png` images (`bar_chart.png`, `pie_chart.png`, `histogram.png`, `dashboard.png`).
