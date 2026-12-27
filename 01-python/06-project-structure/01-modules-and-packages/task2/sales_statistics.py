def mean(data):
    if len(data) == 0:
        return 0
    return sum(data) / len(data)


def median(data):
    if len(data) == 0:
        return 0
    data = sorted(data)
    n = len(data)
    if n % 2 == 1:
        return data[n // 2]
    return (data[n // 2 - 1] + data[n // 2]) / 2


def data_range(data):
    if len(data) == 0:
        return 0
    return max(data) - min(data)


if __name__ == "__main__":
    data = [100, 200, 300, 400, 500]
    print(mean(data))
    print(median(data))
    print(data_range(data))
