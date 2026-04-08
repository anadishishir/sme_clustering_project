SME Behavioral Peer-Grouping for Credit Monitoring
Unsupervised Learning Pipeline for Fintech Risk Management
Project Overview
In commercial banking, traditional credit scoring often treats Small and Medium Enterprises (SMEs) as a monolith. This project implements an Unsupervised Learning pipeline to discover hidden "Peer Groups" among 4,000+ bank clients based on their transactional behavior, cash flow stability, and sector-specific patterns.

By identifying these archetypes, financial institutions can move from generic credit limits to behavior-based risk monitoring.

Technical Architecture
The project is built as a production-ready pipeline consisting of three core layers:

Data Engineering Layer: Automated ingestion of raw banking data into a SQLite relational database to simulate a professional data warehouse environment.

Machine Learning Layer: * Feature Engineering: SQL-based extraction and normalization of financial features (Balance, Activity Frequency, Campaign Engagement).

Spectral Clustering: A graph-based clustering approach used to identify complex, non-linear relationships between SME profiles.

Dimensionality Reduction: Used PCA to project high-dimensional financial data into a 2D space for stakeholder visualization.

Deployment Layer (API): A Flask REST API that uses a K-Nearest Neighbors (KNN) Bridge to assign new, real-time incoming data to the discovered peer groups.

Key Features
SQL-First Approach: Demonstrates proficiency in relational data handling and schema-based feature extraction.

Advanced Clustering: Moves beyond basic K-Means by using Spectral Clustering to find "communities" of similar business behaviors.

Production Persistence: All preprocessing artifacts (Scalers, Encoders) and the trained model are serialized via joblib for consistency between the notebook and the API.

Real-time Inference: The Flask API provides instant risk-profiling for new account applications.

Data Insights & Clusters
Through the unsupervised pipeline, we identified 4 distinct SME archetypes:

Group 0 (The Stable SME): High average balance, low transaction frequency, low risk.

Group 1 (The High-Growth SME): Low balance but extremely high transaction duration and frequency.

Group 2 (The Seasonal/Volatile): Highly erratic cash flow patterns requiring closer credit monitoring.

Group 3 (The Mature Corporate): High age of account, consistent but moderate balance.

Tech Stack
Language: Python 3.x

Database: SQLite3

Libraries: Pandas, Scikit-Learn, NumPy, Matplotlib, Seaborn

API Framework: Flask

Deployment Tools: Joblib (Serialization)

Project Structure
Plaintext
├── sme_clustering.ipynb      # End-to-end Data Science workflow
├── app.py                   # Flask API for real-time peer assignment
├── sme_banking.db           # SQLite database containing client records
├── models/
│   ├── fintech_scaler.pkl   # Serialized StandardScaler
│   ├── sme_knn_model.pkl    # Serialized KNN Bridge model
│   └── job_encoder.pkl      # Serialized Sector Encoder
└── README.md                # Project documentation
Future Enhancements
Dynamic Thresholding: Integrating real-time market volatility data to adjust cluster boundaries.

SHAP Integration: Adding an "Explainability" layer to the API to show exactly why an SME was assigned to a specific risk group. 