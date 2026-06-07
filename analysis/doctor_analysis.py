import pandas as pd


def get_total_doctors(engine):
    query = """
    SELECT COUNT(*) AS total_doctors
    FROM doctors;
    """
    return pd.read_sql(query, engine)


def get_doctors_per_department(engine):
    query = """
    SELECT d.department_name,
           COUNT(doc.doctor_id) AS total_doctors
    FROM departments d
    JOIN doctors doc
    ON d.department_id = doc.department_id
    GROUP BY d.department_name
    ORDER BY total_doctors DESC;
    """
    return pd.read_sql(query, engine)


def get_average_experience(engine):
    query = """
    SELECT ROUND(AVG(experience_years), 2) AS average_experience
    FROM doctors;
    """
    return pd.read_sql(query, engine)


def get_patients_handled_per_doctor(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(p.patient_id) AS total_patients
    FROM doctors d
    LEFT JOIN patients p
    ON d.doctor_id = p.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_patients DESC;
    """
    return pd.read_sql(query, engine)