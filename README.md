

👤 Author

Badal Singh

Email singh.badal3375@gmail.com 



Data Analyst / Data Scientist





🛒 Customer Shopping Trends Analysis

An end-to-end Data Analytics project that analyzes customer shopping behavior using SQL, Python (Pandas & Seaborn), Tableau, and an interactive Streamlit dashboard.
The project provides business insights such as sales trends, customer demographics, and purchasing patterns.

📌 Project Overview

This project focuses on:

Understanding customer purchase behavior

Analyzing sales trends over time

Identifying high-performing categories and cities

Visualizing insights for business decision-making

🧰 Tech Stack

Python (Pandas, NumPy)

SQL (MySQL / SQLite / PostgreSQL compatible)

Seaborn & Matplotlib (EDA & visualizations)

Tableau (Interactive BI dashboards)

Streamlit (Web-based analytics dashboard)

Faker (Synthetic data generation)

📁 Project Structure
Customer_Shopping_Trends/
│
├── customer_shopping.csv        # Generated dataset
├── generate_dataset.py          # Dataset generation script
├── sql_queries.sql              # SQL analysis queries
├── app.py                       # Streamlit dashboard
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation

📊 Dataset Description
Column Name	Description
CustomerID	Unique customer identifier
Gender	Male / Female
Age	Customer age (18–65)
Category	Product category
PurchaseAmount	Amount spent (₹)
PaymentMethod	Mode of payment
City	Customer city
PurchaseDate	Date of purchase (YYYY-MM-DD)

📌 Dataset contains 5,000+ realistic records.

⚙️ How to Run the Project
1️⃣ Create Virtual Environment (Optional)
python -m venv venv
venv\Scripts\activate

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Generate Dataset
python generate_dataset.py


✔️ This creates customer_shopping.csv

4️⃣ Run SQL Analysis

Import CSV into your database

Execute queries from sql_queries.sql

5️⃣ Run Streamlit Dashboard
streamlit run app.py

📈 Key Analyses Performed
🔹 SQL Analysis

Total & average sales

Category-wise revenue

City-wise performance

Monthly sales trends

High-value customers

🔹 Python EDA

Sales distribution

Gender vs spending

Age group analysis

Time-series trends

🔹 Tableau Dashboard

Interactive sales dashboards

Filters by city, category, gender

Trend analysis visuals

📊 Sample Visualizations

Category-wise Sales (Bar Chart)

Monthly Sales Trend (Line Chart)

Payment Method Distribution (Pie Chart)

Gender-wise Spending (Box Plot)

City-wise Revenue (Map/Bar)

🚀 Streamlit Dashboard Features

Dynamic filters

KPI metrics

Real-time visual updates

Clean, responsive UI

🎯 Business Insights

Electronics and Clothing generate highest revenue

Metro cities contribute majority of sales

UPI and Card payments dominate transactions

Age group 26–35 shows highest spending behavior

📌 Use Cases

Data Analyst portfolio project

Final-year academic project

Business intelligence demo

Interview case study

🧠 Future Enhancements

Add customer segmentation (RFM)

Predictive modeling (ML)

Cloud deployment (AWS/GCP)

Automated ETL pipeline

 
