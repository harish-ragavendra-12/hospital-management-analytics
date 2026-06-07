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