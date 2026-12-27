from .metrics import total_revenue, average_revenue
from .cleaning import clean_sales


def generate_report(data):
    clean_data = clean_sales(data)

    dct = {}
    dct["total_revenue"] = total_revenue(clean_data)
    dct["average_revenue"] = average_revenue(clean_data)
    dct["count"] = len(clean_data)

    return dct
