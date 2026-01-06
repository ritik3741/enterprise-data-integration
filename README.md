---

# 📊 Enterprise Data Integration & Management System

An enterprise-style **ETL (Extract, Transform, Load) pipeline** that integrates data from multiple sources, validates and processes it using Python, stores it in a relational database, and exposes the processed data via REST APIs.
This project also demonstrates a **free alternative to Azure Data Factory** using Python-based orchestration and scheduling.

---

## 🚀 Project Overview

In real-world enterprises, data comes from multiple heterogeneous sources such as APIs, files, and databases.
This project simulates an **enterprise data integration workflow** with a focus on:

* Data ingestion from REST APIs and CSV files
* Data validation and transformation
* Reliable data loading with duplicate prevention
* Automated ETL execution (ADF-like orchestration)
* Data exposure through REST APIs
* Logging and error handling for production readiness

---

## 🧠 Architecture

```
Data Sources (REST API, CSV)
            ↓
      Python ETL Pipeline
 (Ingestion → Validation → Transform)
            ↓
     Relational Database (SQLite)
            ↓
        REST API Layer
            ↓
     Scheduler (Automation)
```

---

## 🛠️ Technologies Used

* **Python** – Core ETL logic and orchestration
* **Flask** – REST API development
* **Pandas** – Data transformation and validation
* **SQLite** – Relational data storage
* **Requests** – API data ingestion
* **Logging** – Monitoring and error tracking
* **Git & GitHub** – Version control

---

## 📂 Project Structure

```
enterprise-data-integration/
│── source_api.py        # Mock REST API data source
│── employees.csv        # CSV data source
│── transform.py         # Data validation & transformation
│── database.py          # Database schema
│── load.py              # ETL load logic
│── pipeline.py          # Automated ETL pipeline (ADF alternative)
│── api_layer.py         # REST API to expose processed data
│── logger_config.py     # Logging configuration
│── enterprise.db        # SQLite database
│── pipeline.log         # Execution logs
│── requirements.txt     # Project dependencies
│── README.md            # Project documentation
```

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ritik3741/enterprise-data-integration.git
cd enterprise-data-integration
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

### Step 1: Start the Source API

```bash
python source_api.py
```

Access:

```
http://localhost:5000/employees
```

---

### Step 2: Create Database

```bash
python database.py
```

---

### Step 3: Run ETL Pipeline (Manual)

```bash
python pipeline.py
```

This will:

* Fetch data from API & CSV
* Validate and transform data
* Load data into the database
* Log execution status

---

### Step 4: Start Data Access API

```bash
python api_layer.py
```

Access processed data:

```
http://127.0.0.1:7000/employees
```

---

## ⏰ Automation (ADF-Free Alternative)

Instead of Azure Data Factory, this project uses:

* **Python-based orchestration**
* **Windows Task Scheduler** (or Cron on Linux)

This provides:

* Scheduled ETL execution
* Centralized logging
* Retry-ready design

---

## 🛡️ Key Features

* ✅ Multi-source data ingestion (API + CSV)
* ✅ Data validation and cleaning
* ✅ Duplicate prevention using primary keys
* ✅ Automated ETL pipeline
* ✅ REST API for data access
* ✅ Logging and error handling
* ✅ Zero cloud cost (ADF alternative)

---

## 🧪 Sample Output

```json
[
  [1, "Ritik", "IT", 60000, "API", "2025-01-05 10:30:12"],
  [2, "Aman", "HR", 45000, "API", "2025-01-05 10:30:12"],
  [3, "Neha", "Finance", 50000, "CSV", "2025-01-05 10:30:12"]
]
```

---

## 📈 Future Enhancements

* Azure Data Factory integration
* Azure SQL Database support
* Authentication for REST APIs
* Data quality metrics & alerts
* CI/CD pipeline with GitHub Actions

---

## 🧠 Interview Explanation (Short)

> “I built an enterprise data integration system that ingests data from APIs and files, validates and transforms it using Python, stores it in a relational database with duplicate prevention, and exposes it through REST APIs. I also implemented an automated ETL orchestration as a free alternative to Azure Data Factory.”

---

## 📌 Author

**Ritik Kumar**
Aspiring Data Engineer | Cloud & ETL Enthusiast

---

### ⭐ If you like this project,please give it a star on GitHub!

---
