import pandas as pd


# =========================
# KPI QUERIES
# =========================

def get_total_patients(engine):
    query = """
    SELECT COUNT(*) AS total_patients
    FROM patients;
    """
    return pd.read_sql(query, engine)


def get_average_age(engine):
    query = """
    SELECT ROUND(AVG(age), 2) AS average_age
    FROM patients;
    """
    return pd.read_sql(query, engine)


def get_average_length_of_stay(engine):
    query = """
    SELECT ROUND(
        AVG(discharge_date - admission_date),
        2
    ) AS avg_stay_days
    FROM patients
    WHERE discharge_date IS NOT NULL;
    """
    return pd.read_sql(query, engine)


# =========================
# DEMOGRAPHICS
# =========================

def get_gender_distribution(engine):
    query = """
    SELECT gender,
           COUNT(*) AS patient_count
    FROM patients
    GROUP BY gender;
    """
    return pd.read_sql(query, engine)


def get_age_group_distribution(engine):
    query = """
    SELECT
        CASE
            WHEN age < 18 THEN 'Children'
            WHEN age BETWEEN 18 AND 35 THEN 'Young Adults'
            WHEN age BETWEEN 36 AND 60 THEN 'Adults'
            ELSE 'Senior Citizens'
        END AS age_group,
        COUNT(*) AS patient_count
    FROM patients
    GROUP BY age_group;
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


# =========================
# DISEASE ANALYSIS
# =========================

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


def get_disease_revenue(engine):
    query = """
    SELECT disease,
           SUM(treatment_cost) AS total_revenue
    FROM patients
    GROUP BY disease
    ORDER BY total_revenue DESC;
    """
    return pd.read_sql(query, engine)


# =========================
# INSURANCE ANALYSIS
# =========================

def get_insurance_distribution(engine):
    query = """
    SELECT insurance_status,
           COUNT(*) AS patient_count
    FROM patients
    GROUP BY insurance_status;
    """
    return pd.read_sql(query, engine)


# =========================
# ADMISSION ANALYSIS
# =========================

def get_monthly_admissions(engine):
    query = """
    SELECT DATE_TRUNC('month', admission_date) AS month,
           COUNT(*) AS admissions
    FROM patients
    GROUP BY month
    ORDER BY month;
    """
    return pd.read_sql(query, engine)


def get_longest_stay_patients(engine):
    query = """
    SELECT patient_name,
           discharge_date - admission_date AS stay_days
    FROM patients
    WHERE discharge_date IS NOT NULL
    ORDER BY stay_days DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)