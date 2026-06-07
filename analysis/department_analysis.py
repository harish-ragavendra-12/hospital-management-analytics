import pandas as pd


def get_total_departments(engine):
    query = """
    SELECT COUNT(*) AS total_departments
    FROM departments;
    """
    return pd.read_sql(query, engine)


def get_doctors_per_department(engine):
    query = """
    SELECT dep.department_name,
           COUNT(d.doctor_id) AS total_doctors
    FROM departments dep
    LEFT JOIN doctors d
    ON dep.department_id = d.department_id
    GROUP BY dep.department_name;
    """
    return pd.read_sql(query, engine)


def get_patients_per_department(engine):
    query = """
    SELECT dep.department_name,
           COUNT(p.patient_id) AS total_patients
    FROM departments dep
    LEFT JOIN doctors d
    ON dep.department_id = d.department_id
    LEFT JOIN patients p
    ON d.doctor_id = p.doctor_id
    GROUP BY dep.department_name
    ORDER BY total_patients DESC;
    """
    return pd.read_sql(query, engine)