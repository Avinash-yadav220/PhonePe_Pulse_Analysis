
Project Overview
This project is a comprehensive ETL (Extract, Transform, Load) and Data Visualization pipeline designed to analyze the digital payment landscape in India using data from the PhonePe Pulse GitHub repository. The goal is to transform raw, complex JSON data into an interactive dashboard that provide actionable business intelligence for the finance and payment systems domain.

Problem Statement
As digital payment adoption grows, analyzing the dynamics of transactions, user engagement, and insurance-related data becomes critical for improving services. This project aims to analyze aggregated payment values, create geographical maps for total transaction values at state and district levels, and identify top-performing states, districts, and pin codes.


PhonePe Transaction Insights
Project Overview
This project is a comprehensive data engineering and analysis pipeline within the Finance/Payment Systems domain. It involves the end-to-end process of extracting raw data from the PhonePe Pulse GitHub repository, transforming it into a structured relational database, and visualizing findings through an interactive web dashboard.

Problem Statement
As digital payment adoption grows, analyzing the dynamics of transactions, user engagement, and insurance-related data becomes critical for improving services. This project aims to analyze aggregated payment values, create geographical maps for total transaction values at state and district levels, and identify top-performing states, districts, and pin codes.

Key Skills & Technologies
Skills: Data Extraction, SQL Proficiency, Data Visualization, Analytical Thinking, Documentation, Streamlit.
Technologies: Python, SQL (SQLite/MySQL), Pandas, Plotly, Matplotlib, Seaborn, Streamlit, Git.

Business Use Cases
Geographical Insights: Identifying payment trends at regional levels for targeted marketing.
Payment Performance: Evaluating category popularity (e.g., P2P vs. Merchant payments) for strategic investments.
User Engagement: Monitoring activity and app opens to enhance user retention and satisfaction.
Insurance Insights: Analyzing insurance transaction data to improve product offerings.
Fraud Detection: Spotting suspicious activities through transaction pattern analysis.


Project Workflow
Data Extraction: Cloned the GitHub repository and used Python scripts to parse deeply nested JSON files into structured Pandas DataFrames.

SQL Database & Table Creation:
Designed a relational schema with tables for Aggregated, Map, and Top data categories.
Tables include aggregated_transaction, aggregated_user, map_transaction, map_user, and top_transaction.

Data Analysis (EDA):
Utilized Python libraries like Pandas, Matplotlib, and Seaborn to analyze SQL results.
Followed the "UBM" Rule (Univariate, Bivariate, and Multivariate analysis) to explore relationships between variables.
Interactive Dashboard: Developed a Streamlit application to present real-time insights through interactive visualizations like bar charts, pie charts, and trend lines.
Predictive Modeling: Framed the analysis as a regression task to predict transaction amounts using models like XGBoost, incorporating hyperparameter tuning and cross-validation.



Project Results
Data Integration: Successfully integrated 5+ years of raw digital payment data into a searchable database.
Analytical Mastery: Used SQL and Python to derive actionable business insights and visualize regional leaders.
Production Quality: Developed a deployment-ready dashboard with efficient query handling and clean documentation.