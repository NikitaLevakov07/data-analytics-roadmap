from .loader import load_sales
from .cleaning import clean_sales
from .metrics import total_revenue, total_units, top_product


def generate_report(path):
    data = load_sales(path)
    clean_data, invalid, valid = clean_sales(data)

    revenue = total_revenue(clean_data)
    units = total_units(clean_data)
    product, price = top_product(clean_data)

    dct = {}
    dct["Total_revenue"] = revenue
    dct["Total_units"] = units
    dct["Top_product"] = product
    dct["Top_product_revenue"] = price
    dct["Valid_sales"] = valid
    dct["Invalid_sales"] = invalid

    return dct
