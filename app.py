import streamlit as st
import plotly.express as px

from database.db_connection import get_engine

from analysis.patient_analysis import *
from analysis.doctor_analysis import *
from analysis.department_analysis import *
from analysis.appointment_analysis import *
from analysis.revenue_analysis import *

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="Hospital Management Analytics",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Hospital Management Analytics Dashboard")
st.markdown("---")

# -----------------------------
# DATABASE CONNECTION
# -----------------------------

engine = get_engine()

# -----------------------------
# KPI SECTION
# -----------------------------

total_patients = get_total_patients(engine).iloc[0, 0]
total_doctors = get_total_doctors(engine).iloc[0, 0]
total_departments = get_total_departments(engine).iloc[0, 0]
total_appointments = get_total_appointments(engine).iloc[0, 0]
total_revenue = get_total_revenue(engine).iloc[0, 0]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Patients", total_patients)
col2.metric("Doctors", total_doctors)
col3.metric("Departments", total_departments)
col4.metric("Appointments", total_appointments)
col5.metric("Revenue", f"₹{total_revenue:,.2f}")

st.markdown("---")

# -----------------------------
# SIDEBAR
# -----------------------------

analysis_type = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Patient Analysis",
        "Doctor Analysis",
        "Department Analysis",
        "Appointment Analysis",
        "Revenue Analysis"
    ]
)

# ==================================================
# PATIENT ANALYSIS
# ==================================================

if analysis_type == "Patient Analysis":

    st.header("Patient Analysis")

    avg_age = get_average_age(engine)
    top_disease = get_top_disease(engine)
    avg_cost = get_average_treatment_cost(engine)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Age",
        round(avg_age.iloc[0]["average_age"], 2)
    )

    c2.metric(
        "Top Disease",
        top_disease.iloc[0]["disease"]
    )

    c3.metric(
        "Avg Treatment Cost",
        f"₹{avg_cost.iloc[0]['avg_cost']:,.2f}"
    )

    gender_df = get_gender_distribution(engine)

    fig = px.pie(
        gender_df,
        names="gender",
        values="patient_count",
        title="Gender Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    disease_df = get_disease_distribution(engine)

    fig = px.bar(
        disease_df,
        x="disease",
        y="patient_count",
        title="Disease Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    city_df = get_patients_by_city(engine)

    fig = px.bar(
        city_df,
        x="city",
        y="patient_count",
        title="Patients by City"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(city_df, use_container_width=True)

# ==================================================
# DOCTOR ANALYSIS
# ==================================================

elif analysis_type == "Doctor Analysis":

    st.header("Doctor Analysis")

    avg_exp = get_average_experience(engine)

    st.metric(
        "Average Experience",
        round(avg_exp.iloc[0]["average_experience"], 2)
    )

    dept_df = get_doctors_per_department(engine)

    fig = px.bar(
        dept_df,
        x="department_name",
        y="total_doctors",
        title="Doctors Per Department"
    )

    st.plotly_chart(fig, use_container_width=True)

    patient_doc_df = get_patients_handled_per_doctor(engine)

    fig = px.bar(
        patient_doc_df,
        x="doctor_name",
        y="total_patients",
        title="Patients Handled Per Doctor"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(patient_doc_df, use_container_width=True)

# ==================================================
# DEPARTMENT ANALYSIS
# ==================================================

elif analysis_type == "Department Analysis":

    st.header("Department Analysis")

    doctor_dept_df = get_doctors_per_department(engine)

    fig = px.bar(
        doctor_dept_df,
        x="department_name",
        y="total_doctors",
        title="Doctors Per Department"
    )

    st.plotly_chart(fig, use_container_width=True)

    patient_dept_df = get_patients_per_department(engine)

    fig = px.bar(
        patient_dept_df,
        x="department_name",
        y="total_patients",
        title="Patients Per Department"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(patient_dept_df, use_container_width=True)

# ==================================================
# APPOINTMENT ANALYSIS
# ==================================================

elif analysis_type == "Appointment Analysis":

    st.header("Appointment Analysis")

    status_df = get_appointment_status_distribution(engine)

    fig = px.pie(
        status_df,
        names="appointment_status",
        values="total_appointments",
        title="Appointment Status Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    monthly_df = get_monthly_appointments(engine)

    fig = px.line(
        monthly_df,
        x="month",
        y="total_appointments",
        markers=True,
        title="Monthly Appointments"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(monthly_df, use_container_width=True)

# ==================================================
# REVENUE ANALYSIS
# ==================================================

elif analysis_type == "Revenue Analysis":

    st.header("Revenue Analysis")

    payment_df = get_revenue_by_payment_method(engine)

    fig = px.bar(
        payment_df,
        x="payment_method",
        y="revenue",
        title="Revenue By Payment Method"
    )

    st.plotly_chart(fig, use_container_width=True)

    pending_df = get_paid_vs_pending_bills(engine)

    fig = px.pie(
        pending_df,
        names="payment_status",
        values="total_bills",
        title="Paid vs Pending Bills"
    )

    st.plotly_chart(fig, use_container_width=True)

    monthly_rev_df = get_monthly_revenue(engine)

    fig = px.line(
        monthly_rev_df,
        x="month",
        y="revenue",
        markers=True,
        title="Monthly Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(monthly_rev_df, use_container_width=True)