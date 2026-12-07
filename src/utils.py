def get_total(expenses):
    return sum(e['amount'] for e in expenses)

def get_average(expenses):
    if not expenses:
        return 0
    return get_total(expenses) / len(expenses)
