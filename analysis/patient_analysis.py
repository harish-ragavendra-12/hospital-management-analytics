import pandas as pd


def get_total_patients(engine):
    query = """
    SELECT COUNT(*) AS total_patients
    FROM patients;
    """
    return pd.read_sql(query, engine)


def get_average_age(engine):
    query = """
    SELECT ROUND(AVG(age),2) AS average_age
    FROM patients;
    """
    return pd.read_sql(query, engine)


def get_gender_distribution(engine):
    query = """
    SELECT gender,
           COUNT(*) AS patient_count
    FROM patients
    GROUP BY gender;
    """
    return pd.read_sql(query, engine)

def get_disease_distribution(engine):
    query = """
    SELECT disease,
        COUNT(*) AS patient_count
    FROM patients
    GROUP BY disease
    ORDER BY patient_count DESC;
    """
    return pd.read_sql(query, engine)


def get_top_disease(engine):
    query = """
    SELECT disease,
           COUNT(*) AS patient_count
    FROM patients
    GROUP BY disease
    ORDER BY patient_count DESC
    LIMIT 1;
    """
    return pd.read_sql(query, engine)


def get_patients_by_city(engine):
    query = """
    SELECT city,
           COUNT(*) AS patient_count
    FROM patients
    GROUP BY city
    ORDER BY patient_count DESC;
    """
    return pd.read_sql(query, engine)


def get_average_treatment_cost(engine):
    query = """
    SELECT ROUND(AVG(treatment_cost),2) AS avg_cost
    FROM patients;
    """
    return pd.read_sql(query, engine)