import pandas as pd


def get_total_revenue(engine):
    query = """
    SELECT ROUND(SUM(total_amount),2) AS total_revenue
    FROM bills;
    """
    return pd.read_sql(query, engine)


def get_revenue_by_payment_method(engine):
    query = """
    SELECT payment_method,
           ROUND(SUM(total_amount),2) AS revenue
    FROM bills
    GROUP BY payment_method
    ORDER BY revenue DESC;
    """
    return pd.read_sql(query, engine)


def get_paid_vs_pending_bills(engine):
    query = """
    SELECT payment_status,
           COUNT(*) AS total_bills
    FROM bills
    GROUP BY payment_status;
    """
    return pd.read_sql(query, engine)


def get_monthly_revenue(engine):
    query = """
    SELECT DATE_TRUNC('month', bill_date) AS month,
           ROUND(SUM(total_amount),2) AS revenue
    FROM bills
    GROUP BY month
    ORDER BY month;
    """
    return pd.read_sql(query, engine)

def get_average_bill_amount(engine):
    query = """
    SELECT ROUND(AVG(total_amount),2) AS average_bill
    FROM bills;
    """
    return pd.read_sql(query, engine)

def get_revenue_by_department(engine):
    query = """
    SELECT dep.department_name,
           ROUND(SUM(p.treatment_cost),2) AS revenue
    FROM patients p
    JOIN doctors d
        ON p.doctor_id = d.doctor_id
    JOIN departments dep
        ON d.department_id = dep.department_id
    GROUP BY dep.department_name
    ORDER BY revenue DESC;
    """
    return pd.read_sql(query, engine)

def get_top_revenue_departments(engine):
    query = """
    SELECT dep.department_name,
           ROUND(SUM(p.treatment_cost),2) AS revenue
    FROM patients p
    JOIN doctors d
        ON p.doctor_id = d.doctor_id
    JOIN departments dep
        ON d.department_id = dep.department_id
    GROUP BY dep.department_name
    ORDER BY revenue DESC
    LIMIT 10;
    """
    return pd.read_sql(query, engine)

def get_department_revenue_percentage(engine):
    query = """
    SELECT dep.department_name,
           ROUND(SUM(p.treatment_cost),2) AS revenue,
           ROUND(
               SUM(p.treatment_cost) * 100.0 /
               SUM(SUM(p.treatment_cost)) OVER(),
               2
           ) AS revenue_percentage
    FROM patients p
    JOIN doctors d
        ON p.doctor_id = d.doctor_id
    JOIN departments dep
        ON d.department_id = dep.department_id
    GROUP BY dep.department_name
    ORDER BY revenue DESC;
    """
    return pd.read_sql(query, engine)

def get_running_revenue(engine):
    query = """
    SELECT bill_date,
           total_amount,
           SUM(total_amount) OVER(
               ORDER BY bill_date
           ) AS cumulative_revenue
    FROM bills
    ORDER BY bill_date;
    """
    return pd.read_sql(query, engine)

def get_monthly_revenue_growth(engine):
    query = """
    WITH monthly_revenue AS (
        SELECT DATE_TRUNC('month', bill_date) AS month,
               SUM(total_amount) AS revenue
        FROM bills
        GROUP BY month
    )
    SELECT *
    FROM monthly_revenue
    ORDER BY month;
    """
    return pd.read_sql(query, engine)

