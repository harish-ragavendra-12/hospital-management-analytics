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

def get_top_consulted_doctors(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(p.patient_id) AS total_patients
    FROM doctors d
    LEFT JOIN patients p
    ON d.doctor_id = p.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_patients DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)

def get_doctor_rankings(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(p.patient_id) AS total_patients,
           RANK() OVER(
               ORDER BY COUNT(p.patient_id) DESC
           ) AS doctor_rank
    FROM doctors d
    LEFT JOIN patients p
    ON d.doctor_id = p.doctor_id
    GROUP BY d.doctor_name;
    """
    return pd.read_sql(query, engine)

def get_most_experienced_doctors(engine):
    query = """
    SELECT doctor_name,
           experience_years
    FROM doctors
    ORDER BY experience_years DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)

def get_department_average_experience(engine):
    query = """
    SELECT dep.department_name,
           ROUND(AVG(doc.experience_years),2) AS avg_experience
    FROM departments dep
    JOIN doctors doc
    ON dep.department_id = doc.department_id
    GROUP BY dep.department_name
    ORDER BY avg_experience DESC;
    """
    return pd.read_sql(query, engine)

def get_revenue_by_doctor(engine):
    query = """
    SELECT d.doctor_name,
           SUM(p.treatment_cost) AS total_revenue
    FROM doctors d
    JOIN patients p
    ON d.doctor_id = p.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_revenue DESC;
    """
    return pd.read_sql(query, engine)

def get_top_revenue_doctors(engine):
    query = """
    SELECT d.doctor_name,
           SUM(p.treatment_cost) AS total_revenue
    FROM doctors d
    JOIN patients p
    ON d.doctor_id = p.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_revenue DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)

def get_doctors_without_patients(engine):
    query = """
    SELECT d.doctor_name
    FROM doctors d
    LEFT JOIN patients p
    ON d.doctor_id = p.doctor_id
    WHERE p.patient_id IS NULL;
    """
    return pd.read_sql(query, engine)