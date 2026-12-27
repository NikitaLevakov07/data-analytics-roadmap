def clean_sales(data):
    invalid = 0
    valid = 0
    dct = []

    for sale in data:
        try:
            sale["price"] = int(sale["price"])
            sale["quantity"] = int(sale["quantity"])

            if sale["price"] <= 0 or sale["quantity"] <= 0:
                invalid += 1
                continue

            dct.append(sale)
            valid += 1

        except ValueError:
            invalid += 1

    return dct, invalid, valid
