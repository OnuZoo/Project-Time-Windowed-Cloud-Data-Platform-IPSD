
<div align="center">

# 🌍 Time-Windowed Cloud Data Platform

### End-to-End Cloud Data Engineering | Earthquake Analytics

**A production-inspired cloud data engineering platform for processing, validating, storing, and visualizing earthquake events through a time-windowed data pipeline.**

<p>
  <a href="https://github.com/OnuZoo/Project-Time-Windowed-Cloud-Data-Platform-IPSD">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub Repository">
  </a>
  <a href="https://time-windowed-cloud-data-platform-akprasad.streamlit.app/">
    <img src="https://img.shields.io/badge/Live-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Dashboard">
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Apache%20Spark-PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="PySpark">
  <img src="https://img.shields.io/badge/PostgreSQL-Supabase-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
</p>

</div>

---

## 📌 Overview

The **Time-Windowed Cloud Data Platform** is an end-to-end data engineering project designed to demonstrate how a cloud-based analytical data platform can be built using accessible cloud infrastructure and open-source technologies.

The platform processes earthquake event data from public REST APIs through a structured data pipeline, applies data cleaning and quality validation, organizes the processed information into analytical datasets, and stores the results in a cloud-hosted PostgreSQL database.

The processed data is then made accessible through an interactive Streamlit dashboard, enabling users to explore earthquake events, analyze temporal patterns, examine geographical distributions, and monitor pipeline execution records.

The project follows a production-inspired approach to data engineering, emphasizing structured processing, data quality, time-windowed execution, analytical storage, and operational observability.

> **Project Objective:** To design, implement, evaluate, and demonstrate a complete cloud data engineering workflow using a scalable architecture while minimizing infrastructure costs through free-tier cloud services.

---

## 🎯 Project Objectives

- Build an end-to-end data engineering pipeline from external data sources to an analytical dashboard.
- Implement time-windowed data processing to organize and process events based on defined UTC intervals.
- Apply data cleaning, transformation, and validation to improve data quality.
- Design a structured PostgreSQL data warehouse for analytical workloads.
- Implement data quality monitoring and pipeline execution auditing.
- Develop an interactive dashboard for data exploration and visualization.
- Demonstrate cloud-based data engineering without requiring dedicated paid infrastructure.

---

## 🏗️ System Architecture

The platform consists of several interconnected components, each responsible for a specific stage of the data engineering workflow.

```mermaid
flowchart TD
    A["Public REST API<br/>Earthquake Event Data"]

    B["Google Colab<br/>PySpark Data Pipeline"]

    C["Time-Windowed<br/>Data Extraction"]

    D["Data Cleaning<br/>Transformation & Validation"]

    E["Data Quality Gate<br/>Valid / Rejected Records"]

    F["Supabase PostgreSQL<br/>Cloud Analytical Database"]

    G["Fact & Summary Tables"]

    H["Run Audit & Quarantine"]

    I["Streamlit Community Cloud<br/>Interactive Dashboard"]

    J["Analytics & Visualization<br/>Charts · Maps · KPIs"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    F --> H
    G --> I
    H --> I
    I --> J

    style A fill:#E3F2FD,stroke:#1976D2,color:#111
    style B fill:#FFF3E0,stroke:#E65100,color:#111
    style F fill:#E8F5E9,stroke:#2E7D32,color:#111
    style I fill:#FCE4EC,stroke:#C2185B,color:#111
```

### Data Pipeline Workflow

| Stage | Component | Responsibility |
|---|---|---|
| 1. Ingestion | Public REST API | Retrieve earthquake event records |
| 2. Extraction | PySpark / Google Colab | Process data within defined time windows |
| 3. Transformation | PySpark | Clean, normalize, and transform raw records |
| 4. Validation | Data Quality Gate | Validate records and identify rejected data |
| 5. Storage | Supabase PostgreSQL | Store processed events and analytical datasets |
| 6. Monitoring | Run Audit | Record execution status and processing metrics |
| 7. Visualization | Streamlit | Present interactive analytics and data exploration |

---

## ✨ Key Features

### 🔄 Time-Windowed Data Processing

The pipeline is designed around configurable time intervals, allowing earthquake records to be processed within specific temporal boundaries.

This approach supports structured data extraction and helps establish a foundation for repeatable incremental processing workflows.

### 🧹 Data Cleaning & Quality Validation

The data processing workflow focuses on maintaining data integrity through validation and transformation.

Key data quality considerations include:

- Event identifier uniqueness.
- Valid geographical coordinates.
- Non-negative magnitude and depth values.
- Consistent UTC timestamps.
- Standardized event categories.
- Separation of valid and rejected records.

### 🗄️ Cloud Analytical Database

The platform uses Supabase PostgreSQL to organize processed data into structured analytical tables.

The database includes:

- Fact tables for earthquake event records.
- Summary tables for analytical aggregation.
- Execution audit records.
- Quarantine records for rejected data.
- Indexes to support temporal and regional data access.

### 📊 Interactive Analytics Dashboard

The Streamlit dashboard provides an interactive interface for exploring earthquake data.

Dashboard capabilities include:

- Key performance indicators for filtered events.
- Maximum earthquake magnitude.
- Total event records.
- Tsunami event flags.
- Daily earthquake event trends.
- Hourly event distribution.
- Magnitude and depth distribution.
- Top earthquake regions.
- Geographical earthquake visualization.
- Data explorer with searchable event records.
- Pipeline execution history.

### 🕒 Pipeline Execution Monitoring

The platform maintains execution records to support pipeline observability.

The audit table tracks:

- Pipeline run identifier.
- Processing window start and end.
- Raw record count.
- Clean record count.
- Rejected record count.
- Execution duration.
- Pipeline status.

### ☁️ Cloud-Based Deployment

The project is designed to operate using cloud services without requiring a dedicated physical server.

| Component | Platform |
|---|---|
| Data Processing | Google Colab |
| Data Transformation | PySpark |
| Analytical Database | Supabase PostgreSQL |
| Source Code Management | GitHub |
| Dashboard Framework | Streamlit |
| Dashboard Hosting | Streamlit Community Cloud |

---

## 🧰 Technology Stack

<div align="center">

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PySpark | Distributed-style data processing and transformation |
| Google Colab | Cloud-based development and execution environment |
| Public REST API | External earthquake event data source |
| Pandas | Data manipulation and analytical processing |
| NumPy | Numerical operations |
| PostgreSQL | Relational analytical database |
| Supabase | Managed cloud database infrastructure |
| Streamlit | Interactive web dashboard |
| Plotly | Interactive charts and geographical visualization |
| GitHub | Source code management and collaboration |

</div>

---

## 🗃️ Database Design

The database is designed to separate event-level data, aggregated analytical data, and pipeline execution metadata.

### Core Tables

| Table | Description |
|---|---|
| `fact_earthquake` | Stores validated earthquake event records |
| `run_audit` | Stores pipeline execution metadata and status |
| `quarantine_earthquake` | Stores rejected records and rejection reasons |
| `summary_magnitude` | Aggregated statistics by magnitude category |
| `summary_depth` | Aggregated statistics by depth category |
| `summary_hourly` | Hourly earthquake event aggregation |
| `summary_region` | Regional earthquake statistics |

### Data Model

```mermaid
erDiagram
    RUN_AUDIT ||--o{ FACT_EARTHQUAKE : tracks
    RUN_AUDIT ||--o{ QUARANTINE_EARTHQUAKE : records

    RUN_AUDIT {
        uuid run_id PK
        timestamptz window_start_utc
        timestamptz window_end_utc
        integer raw_count
        integer clean_count
        integer rejected_count
        float execution_duration_sec
        text status
    }

    FACT_EARTHQUAKE {
        text event_id PK
        timestamptz time_utc
        float magnitude
        text place
        float latitude
        float longitude
        float depth_km
        integer tsunami
        text region
        uuid run_id FK
    }

    QUARANTINE_EARTHQUAKE {
        uuid run_id FK
        text event_id
        text reject_reason
        jsonb raw_record
    }

    SUMMARY_MAGNITUDE {
        text magnitude_category PK
        integer event_count
        float avg_magnitude
        float max_magnitude
    }

    SUMMARY_DEPTH {
        text depth_category PK
        integer event_count
        float avg_depth_km
        float max_magnitude
    }

    SUMMARY_HOURLY {
        date date_utc PK
        smallint hour_utc PK
        integer event_count
        float avg_magnitude
        float max_magnitude
    }

    SUMMARY_REGION {
        text region PK
        integer event_count
        float avg_magnitude
        float max_magnitude
        integer tsunami_count
    }
```

---

## 📂 Repository Structure

```text
Project-Time-Windowed-Cloud-Data-Platform-IPSD/
│
├── notebooks/
│   └── Data Engineering Pipeline
│       └── Google Colab / PySpark Workflow
│
├── app.py
│   └── Streamlit Analytics Dashboard
│
├── SQL.sql
│   └── PostgreSQL Schema & Database Setup
│
├── requirements.txt
│   └── Python Dependencies
│
├── secrets.toml.example
│   └── Example Database Connection Configuration
│
├── .gitignore
│   └── Git Ignore Rules
│
└── README.md
    └── Project Documentation
```

---

## 🚀 Getting Started

### Prerequisites

Before running the project, ensure that the following are available:

- Python 3.x
- Git
- A Supabase account
- A Google account for Google Colab
- A public REST API endpoint providing earthquake event data

### 1. Clone the Repository

```bash
git clone https://github.com/OnuZoo/Project-Time-Windowed-Cloud-Data-Platform-IPSD.git

cd Project-Time-Windowed-Cloud-Data-Platform-IPSD
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase PostgreSQL

Create a Supabase project and obtain the PostgreSQL connection string from the database connection settings.

Open the Supabase SQL Editor and execute:

```text
SQL.sql
```

This initializes the database schema required by the dashboard and data pipeline.

### 5. Configure Database Credentials

Create a local Streamlit secrets configuration.

```bash
mkdir .streamlit
```

Copy the example configuration:

```bash
cp secrets.toml.example .streamlit/secrets.toml
```

On Windows, you may also copy the file manually.

Edit `.streamlit/secrets.toml`:

```toml
SUPABASE_DB_URL = "postgresql://YOUR_USER:YOUR_PASSWORD@YOUR_HOST:5432/postgres"
```

Replace the placeholder values with your actual Supabase PostgreSQL connection details.

> Never commit database credentials, passwords, or private connection strings to GitHub.

### 6. Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will become available at:

```text
http://localhost:8501
```

If no database configuration is detected, the dashboard uses generated demonstration data.

---

## 📈 Dashboard Preview

The platform provides multiple analytical views for exploring earthquake activity.

| Dashboard Section | Description |
|---|---|
| KPI Overview | Event count, maximum magnitude, database total, tsunami flags |
| Time-Series Analytics | Daily and hourly event trends |
| Magnitude Analytics | Earthquake magnitude distribution |
| Depth Analytics | Earthquake depth distribution |
| Regional Analytics | Top regions based on event count |
| Geographical Map | Earthquake locations across the globe |
| Data Explorer | Searchable and filterable event records |
| Run History | Pipeline execution and audit information |

### Live Dashboard

**Explore the deployed application:**

[Open Time-Windowed Cloud Data Platform Dashboard](https://time-windowed-cloud-data-platform-akprasad.streamlit.app/)

---

## 🔐 Security & Data Integrity

The platform incorporates database-level controls and validation mechanisms to support reliable data storage.

- PostgreSQL constraints enforce valid values for selected data fields.
- Primary keys help prevent duplicate event identifiers.
- Foreign key relationships maintain pipeline run traceability.
- Quarantine storage preserves records rejected by data quality validation.
- Row Level Security (RLS) is enabled on the analytical tables.
- Database access is configured through private connection credentials.
- Sensitive configuration files are excluded from source control.

The dashboard accesses PostgreSQL using a configured database connection rather than exposing database credentials through public client-side interfaces.

---

## 🎓 Academic Context

This project is developed as part of an Information Processing and System Design (IPSD) learning initiative.

It demonstrates the practical application of data engineering concepts through an end-to-end implementation involving data ingestion, processing, validation, cloud storage, analytical modeling, monitoring, and visualization.

The project aims to bridge the gap between theoretical data engineering concepts and practical cloud-based implementation.

---

## 🔮 Future Development

Potential areas for further improvement include:

- Automated pipeline scheduling.
- Fully incremental ingestion and deduplication.
- Improved pipeline retry and recovery mechanisms.
- Automated data quality reporting.
- Expanded analytical dashboards.
- Additional geographical and temporal visualizations.
- Automated pipeline testing.
- Enhanced operational monitoring.
- Scalable processing for larger datasets.

---

## 👥 Contributors

Developed by **OnuZoo Project Team**

GitHub Organization: [OnuZoo](https://github.com/OnuZoo)

Project Repository:

[Project-Time-Windowed-Cloud-Data-Platform-IPSD](https://github.com/OnuZoo/Project-Time-Windowed-Cloud-Data-Platform-IPSD)

---

## 📄 License

This project is intended for educational, research, and demonstration purposes.

Please refer to the repository's license information before redistributing or reusing the source code.

---

<div align="center">

### Built with ☁️ Cloud Technology, 📊 Data Engineering, and 🐍 Python

**Transforming raw earthquake data into meaningful insights.**

</div>
