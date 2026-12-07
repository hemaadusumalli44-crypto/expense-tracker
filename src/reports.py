def category_report(expenses):
    report = {}
    for e in expenses:
        report[e['category']] = report.get(e['category'], 0) + e['amount']
    return report

def analysis(expenses):
    if not expenses:
        return None
    total = sum(e['amount'] for e in expenses)
    avg = total / len(expenses)
    highest = max(expenses, key=lambda x: x['amount'])
    return {"total": total, "average": avg, "highest": highest, "count": len(expenses)}
