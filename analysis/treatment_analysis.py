import pandas as pd


def get_total_treatments(engine):
    query = """
    SELECT COUNT(*) AS total_treatments
    FROM treatments;
    """
    return pd.read_sql(query, engine)


def get_treatment_frequency(engine):
    query = """
    SELECT treatment_name,
           COUNT(*) AS frequency
    FROM treatments
    GROUP BY treatment_name
    ORDER BY frequency DESC;
    """
    return pd.read_sql(query, engine)


def get_top_treatments(engine):
    query = """
    SELECT treatment_name,
           COUNT(*) AS frequency
    FROM treatments
    GROUP BY treatment_name
    ORDER BY frequency DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)


def get_average_treatment_cost(engine):
    query = """
    SELECT ROUND(AVG(treatment_cost),2) AS average_cost
    FROM treatments;
    """
    return pd.read_sql(query, engine)


def get_treatment_revenue(engine):
    query = """
    SELECT treatment_name,
           ROUND(SUM(treatment_cost),2) AS revenue
    FROM treatments
    GROUP BY treatment_name
    ORDER BY revenue DESC;
    """
    return pd.read_sql(query, engine)


def get_monthly_treatments(engine):
    query = """
    SELECT DATE_TRUNC('month', treatment_date) AS month,
           COUNT(*) AS total_treatments
    FROM treatments
    GROUP BY month
    ORDER BY month;
    """
    return pd.read_sql(query, engine)


def get_top_doctors_by_treatments(engine):
    query = """
    SELECT d.doctor_name,
           COUNT(t.treatment_id) AS treatments_handled
    FROM treatments t
    JOIN doctors d
    ON t.doctor_id = d.doctor_id
    GROUP BY d.doctor_name
    ORDER BY treatments_handled DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)