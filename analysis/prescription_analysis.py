import pandas as pd


def get_total_prescriptions(engine):
    query = """
    SELECT COUNT(*) AS total_prescriptions
    FROM prescriptions;
    """
    return pd.read_sql(query, engine)


def get_most_prescribed_medicines(engine):
    query = """
    SELECT medicine_name,
           COUNT(*) AS prescription_count
    FROM prescriptions
    GROUP BY medicine_name
    ORDER BY prescription_count DESC;
    """
    return pd.read_sql(query, engine)


def get_top_medicines(engine):
    query = """
    SELECT medicine_name,
           COUNT(*) AS prescription_count
    FROM prescriptions
    GROUP BY medicine_name
    ORDER BY prescription_count DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)


def get_prescriptions_per_doctor(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(p.prescription_id) AS total_prescriptions
    FROM prescriptions p
    JOIN doctors d
    ON p.doctor_id = d.doctor_id
    GROUP BY d.doctor_name
    ORDER BY total_prescriptions DESC;
    """
    return pd.read_sql(query, engine)


def get_average_prescription_duration(engine):
    query = """
    SELECT ROUND(AVG(duration_days),2) AS avg_duration
    FROM prescriptions;
    """
    return pd.read_sql(query, engine)


def get_monthly_prescriptions(engine):
    query = """
    SELECT DATE_TRUNC('month', prescription_date) AS month,
           COUNT(*) AS total_prescriptions
    FROM prescriptions
    GROUP BY month
    ORDER BY month;
    """
    return pd.read_sql(query, engine)