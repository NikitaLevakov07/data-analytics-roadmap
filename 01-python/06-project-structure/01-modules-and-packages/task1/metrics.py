def revenue(price, quantity):
    return price * quantity


def profit(revenue, costs):
    return revenue - costs


def aov(revenue, orders):
    return revenue / orders


def conversion(visitors, buyers):
    return (buyers / visitors) * 100
