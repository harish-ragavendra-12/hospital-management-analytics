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