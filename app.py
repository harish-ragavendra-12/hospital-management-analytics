import streamlit as st
import plotly.express as px

from database.db_connection import get_engine

from analysis.patient_analysis import *
from analysis.doctor_analysis import *
from analysis.appointment_analysis import *
from analysis.revenue_analysis import *
from analysis.treatment_analysis import *
from analysis.prescription_analysis import *

st.set_page_config(
    page_title="Hospital Management Analytics Dashboard",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Hospital Management Analytics Dashboard")
st.markdown("---")

engine = get_engine()

# =========================
# GLOBAL KPIs
# =========================

total_patients = get_total_patients(engine).iloc[0, 0]
total_doctors = get_total_doctors(engine).iloc[0, 0]
total_appointments = get_total_appointments(engine).iloc[0, 0]
total_treatments = get_total_treatments(engine).iloc[0, 0]
total_prescriptions = get_total_prescriptions(engine).iloc[0, 0]
total_revenue = get_total_revenue(engine).iloc[0, 0]

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric("Patients", total_patients)
col2.metric("Doctors", total_doctors)
col3.metric("Appointments", total_appointments)
col4.metric("Treatments", total_treatments)
col5.metric("Prescriptions", total_prescriptions)
col6.metric("Revenue", f"₹{total_revenue:,.2f}")

st.markdown("---")

analysis_type = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Overview",
        "Patient Analytics",
        "Doctor Analytics",
        "Appointment Analytics",
        "Revenue Analytics",
        "Treatment Analytics",
        "Prescription Analytics"
    ]
)

# =========================
# OVERVIEW
# =========================

if analysis_type == "Overview":

    st.header("Hospital Overview")

    c1, c2, c3 = st.columns(3)
    c1.metric("Patients", total_patients)
    c2.metric("Doctors", total_doctors)
    c3.metric("Appointments", total_appointments)

    c4, c5, c6 = st.columns(3)
    c4.metric("Treatments", total_treatments)
    c5.metric("Prescriptions", total_prescriptions)
    c6.metric("Revenue", f"₹{total_revenue:,.2f}")

# =========================
# PATIENT ANALYTICS
# =========================

elif analysis_type == "Patient Analytics":

    st.header("👥 Patient Analytics")

    avg_age = get_average_age(engine).iloc[0]["average_age"]
    avg_stay = get_average_length_of_stay(engine).iloc[0]["avg_stay_days"]
    top_disease = get_top_disease(engine).iloc[0]["disease"]

    c1, c2, c3 = st.columns(3)
    c1.metric("Average Age", avg_age)
    c2.metric("Average Stay (Days)", avg_stay)
    c3.metric("Top Disease", top_disease)

    gender_df = get_gender_distribution(engine)
    st.plotly_chart(
        px.pie(gender_df, names="gender", values="patient_count",
               title="Gender Distribution"),
        use_container_width=True
    )

    age_df = get_age_group_distribution(engine)
    st.plotly_chart(
        px.bar(age_df, x="age_group", y="patient_count",
               title="Age Group Distribution"),
        use_container_width=True
    )

    disease_df = get_disease_distribution(engine)
    st.plotly_chart(
        px.bar(disease_df, x="disease", y="patient_count",
               title="Disease Distribution"),
        use_container_width=True
    )

    insurance_df = get_insurance_distribution(engine)
    st.plotly_chart(
        px.pie(insurance_df, names="insurance_status",
               values="patient_count",
               title="Insurance Distribution"),
        use_container_width=True
    )

    admissions_df = get_monthly_admissions(engine)
    st.plotly_chart(
        px.line(admissions_df, x="month", y="admissions",
                markers=True, title="Monthly Admissions"),
        use_container_width=True
    )

# =========================
# DOCTOR ANALYTICS
# =========================

elif analysis_type == "Doctor Analytics":

    st.header("👨‍⚕️ Doctor Analytics")

    avg_exp = get_average_experience(engine).iloc[0]["average_experience"]

    st.metric("Average Experience", avg_exp)

    dept_df = get_doctors_per_department(engine)
    st.plotly_chart(
        px.bar(dept_df, x="department_name", y="total_doctors",
               title="Doctors Per Department"),
        use_container_width=True
    )

    patients_doc_df = get_patients_handled_per_doctor(engine)
    st.plotly_chart(
        px.bar(patients_doc_df, x="doctor_name", y="total_patients",
               title="Patients Handled Per Doctor"),
        use_container_width=True
    )

    top_doc_df = get_top_consulted_doctors(engine)
    st.plotly_chart(
        px.bar(top_doc_df, x="doctor_name", y="total_patients",
               title="Top Consulted Doctors"),
        use_container_width=True
    )

    revenue_doc_df = get_revenue_by_doctor(engine)
    st.plotly_chart(
        px.bar(revenue_doc_df, x="doctor_name", y="total_revenue",
               title="Revenue By Doctor"),
        use_container_width=True
    )

# =========================
# APPOINTMENT ANALYTICS
# =========================

elif analysis_type == "Appointment Analytics":

    st.header("📅 Appointment Analytics")

    status_df = get_appointment_status_distribution(engine)

    st.plotly_chart(
        px.pie(status_df,
               names="appointment_status",
               values="total_appointments",
               title="Appointment Status"),
        use_container_width=True
    )

    monthly_df = get_monthly_appointments(engine)

    st.plotly_chart(
        px.line(monthly_df,
                x="month",
                y="total_appointments",
                markers=True,
                title="Monthly Appointments"),
        use_container_width=True
    )

    dept_df = get_appointments_by_department(engine)

    st.plotly_chart(
        px.bar(dept_df,
               x="department_name",
               y="total_appointments",
               title="Appointments By Department"),
        use_container_width=True
    )

    doctor_df = get_top_appointment_doctors(engine)

    st.plotly_chart(
        px.bar(doctor_df,
               x="doctor_name",
               y="total_appointments",
               title="Top Appointment Doctors"),
        use_container_width=True
    )

    ranking_df = get_doctor_appointment_rankings(engine)
    st.dataframe(ranking_df, use_container_width=True)

# =========================
# REVENUE ANALYTICS
# =========================

elif analysis_type == "Revenue Analytics":

    st.header("💰 Revenue Analytics")

    avg_bill = get_average_bill_amount(engine).iloc[0]["average_bill"]
    st.metric("Average Bill Amount", f"₹{avg_bill:,.2f}")

    payment_df = get_revenue_by_payment_method(engine)

    st.plotly_chart(
        px.bar(payment_df,
               x="payment_method",
               y="revenue",
               title="Revenue By Payment Method"),
        use_container_width=True
    )

    pending_df = get_paid_vs_pending_bills(engine)

    st.plotly_chart(
        px.pie(pending_df,
               names="payment_status",
               values="total_bills",
               title="Paid vs Pending Bills"),
        use_container_width=True
    )

    rev_dept_df = get_revenue_by_department(engine)

    st.plotly_chart(
        px.bar(rev_dept_df,
               x="department_name",
               y="revenue",
               title="Revenue By Department"),
        use_container_width=True
    )

    monthly_rev_df = get_monthly_revenue(engine)

    st.plotly_chart(
        px.line(monthly_rev_df,
                x="month",
                y="revenue",
                markers=True,
                title="Monthly Revenue"),
        use_container_width=True
    )

# =========================
# TREATMENT ANALYTICS
# =========================

elif analysis_type == "Treatment Analytics":

    st.header("🏥 Treatment Analytics")

    avg_cost = get_average_treatment_cost(engine).iloc[0]["average_cost"]

    st.metric("Average Treatment Cost", f"₹{avg_cost:,.2f}")

    treatment_df = get_treatment_frequency(engine)

    st.plotly_chart(
        px.bar(treatment_df,
               x="treatment_name",
               y="frequency",
               title="Treatment Frequency"),
        use_container_width=True
    )

    revenue_df = get_treatment_revenue(engine)

    st.plotly_chart(
        px.bar(revenue_df,
               x="treatment_name",
               y="revenue",
               title="Treatment Revenue"),
        use_container_width=True
    )

    monthly_df = get_monthly_treatments(engine)

    st.plotly_chart(
        px.line(monthly_df,
                x="month",
                y="total_treatments",
                markers=True,
                title="Monthly Treatments"),
        use_container_width=True
    )

# =========================
# PRESCRIPTION ANALYTICS
# =========================

elif analysis_type == "Prescription Analytics":

    st.header("💊 Prescription Analytics")

    avg_duration = get_average_prescription_duration(engine).iloc[0]["avg_duration"]

    st.metric("Average Prescription Duration", avg_duration)

    medicine_df = get_top_medicines(engine)

    st.plotly_chart(
        px.bar(medicine_df,
               x="medicine_name",
               y="prescription_count",
               title="Top Medicines"),
        use_container_width=True
    )

    doctor_df = get_prescriptions_per_doctor(engine)

    st.plotly_chart(
        px.bar(doctor_df,
               x="doctor_name",
               y="total_prescriptions",
               title="Prescriptions Per Doctor"),
        use_container_width=True
    )

    monthly_df = get_monthly_prescriptions(engine)

    st.plotly_chart(
        px.line(monthly_df,
                x="month",
                y="total_prescriptions",
                markers=True,
                title="Monthly Prescriptions"),
        use_container_width=True
    )
