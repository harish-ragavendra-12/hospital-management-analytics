import pandas as pd


def get_total_appointments(engine):
    query = """
    SELECT COUNT(*) AS total_appointments
    FROM appointments;
    """
    return pd.read_sql(query, engine)


def get_appointment_status_distribution(engine):
    query = """
    SELECT appointment_status,
           COUNT(*) AS total_appointments
    FROM appointments
    GROUP BY appointment_status;
    """
    return pd.read_sql(query, engine)


def get_monthly_appointments(engine):
    query = """
    SELECT DATE_TRUNC('month', appointment_date) AS month,
           COUNT(*) AS total_appointments
    FROM appointments
    GROUP BY month
    ORDER BY month;
    """
    return pd.read_sql(query, engine)

def get_appointments_by_department(engine):
    query = """
    SELECT dep.department_name,
           COUNT(a.appointment_id) AS total_appointments
    FROM appointments a
    JOIN doctors d
    ON a.doctor_id = d.doctor_id
    JOIN departments dep
    ON d.department_id = dep.department_id
    GROUP BY dep.department_name
    ORDER BY total_appointments DESC;
    """
    return pd.read_sql(query, engine)

def get_appointments_by_doctor(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(a.appointment_id) AS total_appointments
    FROM appointments a
    JOIN doctors d
    ON a.doctor_id = d.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_appointments DESC;
    """
    return pd.read_sql(query, engine)

def get_top_appointment_doctors(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(a.appointment_id) AS total_appointments
    FROM appointments a
    JOIN doctors d
    ON a.doctor_id = d.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_appointments DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)

def get_daily_appointments(engine):
    query = """
    SELECT appointment_date,
           COUNT(*) AS total_appointments
    FROM appointments
    GROUP BY appointment_date
    ORDER BY appointment_date;
    """
    return pd.read_sql(query, engine)

def get_doctor_appointment_rankings(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(a.appointment_id) AS total_appointments,
           RANK() OVER(
               ORDER BY COUNT(a.appointment_id) DESC
           ) AS doctor_rank
    FROM appointments a
    JOIN doctors d
    ON a.doctor_id = d.doctor_id
    GROUP BY d.doctor_name;
    """
    return pd.read_sql(query, engine)

def get_appointment_status_percentage(engine):
    query = """
    SELECT appointment_status,
           ROUND(
               COUNT(*) * 100.0 /
               SUM(COUNT(*)) OVER(),
               2
           ) AS percentage
    FROM appointments
    GROUP BY appointment_status;
    """
    return pd.read_sql(query, engine)

def get_monthly_appointment_growth(engine):
    query = """
    WITH monthly_data AS (
        SELECT DATE_TRUNC('month', appointment_date) AS month,
               COUNT(*) AS total_appointments
        FROM appointments
        GROUP BY month
    )
    SELECT *
    FROM monthly_data
    ORDER BY month;
    """
    return pd.read_sql(query, engine)