# 🏥 Hospital Management Analytics Dashboard

## Project Overview

Hospital Management Analytics Dashboard is a data analytics project built using Python, SQL, PostgreSQL, and Streamlit. The project analyzes hospital operations and provides actionable insights related to patients, doctors, appointments, departments, and revenue.

The dashboard enables users to monitor key hospital metrics through interactive visualizations and business intelligence reports.

---

## Objectives

* Analyze patient demographics and treatment information.
* Monitor doctor performance and workload.
* Track appointment trends and status distribution.
* Evaluate department-level performance.
* Analyze hospital revenue and payment patterns.
* Build an end-to-end analytics solution using SQL and Python.

---

## Tech Stack

### Programming Language

* Python

### Database

* PostgreSQL

### Libraries

* Pandas
* Streamlit
* Plotly
* SQLAlchemy
* Psycopg2

### Tools

* PyCharm
* Git
* GitHub

---

## Database Schema

The project consists of the following tables:

### Patients

Stores patient information such as:

* Patient ID
* Patient Name
* Age
* Gender
* City
* Disease
* Admission Date
* Discharge Date
* Treatment Cost
* Insurance Status

### Doctors

Stores doctor information:

* Doctor ID
* Doctor Name
* Gender
* Department
* Experience Years
* Joining Date

### Departments

Stores hospital department details.

### Appointments

Stores appointment records:

* Appointment ID
* Appointment Date
* Appointment Status
* Patient ID
* Doctor ID

### Treatments

Stores treatment details and treatment costs.

### Prescriptions

Stores prescription information and medication details.

### Bills

Stores billing and payment information.

### Users

Stores application user credentials and roles.

---

## Analytics Modules

### 1. Patient Analytics

#### Business Insights

* Total Patients
* Average Age
* Gender Distribution
* Top Disease
* Disease Distribution
* Patients by City
* Average Treatment Cost

#### Visualizations

* Gender Distribution Pie Chart
* Disease Distribution Bar Chart
* Patients by City Bar Chart

---

### 2. Doctor Analytics

#### Business Insights

* Total Doctors
* Doctors per Department
* Average Experience
* Patients Handled per Doctor

#### Visualizations

* Doctors per Department Bar Chart
* Patients Handled per Doctor Bar Chart

---

### 3. Department Analytics

#### Business Insights

* Total Departments
* Doctors per Department
* Patients per Department

#### Visualizations

* Department-wise Doctor Distribution
* Department-wise Patient Distribution

---

### 4. Appointment Analytics

#### Business Insights

* Total Appointments
* Appointment Status Distribution
* Monthly Appointments

#### Visualizations

* Appointment Status Pie Chart
* Monthly Appointments Trend Line Chart

---

### 5. Revenue Analytics

#### Business Insights

* Total Revenue
* Revenue by Payment Method
* Paid vs Pending Bills
* Monthly Revenue

#### Visualizations

* Revenue by Payment Method Bar Chart
* Paid vs Pending Bills Pie Chart
* Monthly Revenue Trend Line Chart

---

## Project Structure

hospital_management_analytics/

├── app.py

├── analysis/

│   ├── patient_analysis.py

│   ├── doctor_analysis.py

│   ├── department_analysis.py

│   ├── appointment_analysis.py

│   └── revenue_analysis.py

├── database/

│   └── db_connection.py

├── data/

├── requirements.txt

└── README.md

---

## Key Performance Indicators (KPIs)

The dashboard provides the following KPIs:

* Total Patients
* Total Doctors
* Total Departments
* Total Appointments
* Total Revenue

---

## How to Run the Project

### 1. Clone Repository

git clone https://github.com/harish-ragavendra-12/hospital-management-analytics.git

cd hospital_management_analytics

### 2. Create Virtual Environment

python -m venv .venv

### 3. Activate Virtual Environment

Windows:

.venv\Scripts\activate

### 4. Install Dependencies

pip install -r requirements.txt

### 5. Configure PostgreSQL Connection

Update database credentials inside:

database/db_connection.py

### 6. Run Streamlit Dashboard

streamlit run app.py

---

## Key Skills Demonstrated

* SQL Query Writing
* PostgreSQL Database Design
* Data Cleaning and Analysis
* Pandas Data Manipulation
* Data Visualization with Plotly
* Interactive Dashboard Development
* Business Analytics
* Streamlit Application Development

---

## Learning Outcomes

This project demonstrates:

* End-to-End Data Analytics Workflow
* Relational Database Design
* SQL-Based Business Insights
* Data Visualization Techniques
* Dashboard Development Best Practices
* Real-World Healthcare Analytics Use Cases

---

## Future Enhancements

* Treatment Analytics Dashboard
* Prescription Analytics Dashboard
* Patient Admission Trend Analysis
* Revenue Forecasting
* Doctor Performance Scorecards
* Advanced Dashboard Filters
* User Authentication and Authorization
* Export Reports to Excel/PDF

---

## Author

Harish Ragavendra

Aspiring Data Analyst / Data Scientist

Skills: Python, SQL, PostgreSQL, Pandas, NumPy, Matplotlib, Plotly, Streamlit, Data Analytics, Data Visualization
