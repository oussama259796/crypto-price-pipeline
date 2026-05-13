🚀 Crypto Data Pipeline (V1)
Project Overview
An automated data engineering pipeline built to extract real-time prices for 5 specific cryptocurrencies using Python and Apache Airflow. The system is designed to run within a Dockerized environment, ensuring scalability and isolation.

Architecture
Extraction: Python script fetching data from a Crypto API.

Orchestration: Apache Airflow managing the DAG execution flow.

Storage: Local CSV files (Bronze Layer) for data persistence.

Deployment: Fully containerized using Docker & Docker-Compose.

Technical Mindset
This project focuses on building a reliable automated system with 100% accuracy and minimal human intervention. It serves as the first milestone in a series of 5 projects aimed at mastering data pipeline engineering and muscle memory.

Current Status
[x] API Extraction (5 Coins).

[x] Airflow DAG Implementation.

[x] Local Storage Logic.

[ ] AWS S3 Integration (Next Step).