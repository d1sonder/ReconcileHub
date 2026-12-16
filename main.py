
orders = [
    {"id": 101, "amount": 1500},
    {"id": 102, "amount": 2300},
    {"id": 103, "amount": 800},
    {"id": 104, "amount": 4500},
    {"id": 105, "amount": 1200},
    {"id": 106, "amount": 3000}
]

payments = [
    {"order_id": 101, "amount": 1500},
    {"order_id": 102, "amount": 2000},
    {"order_id": 103, "amount": 1000},
    {"order_id": 105, "amount": 1200},
    {"order_id": 106, "amount": 2500}
]

def find_payment(order_id, payments):
    for payment in payments:
        if payment["order_id"] == order_id:
            return payment
    return None

def check_payment(order, payment):
    check = {
        "order_id" : order["id"],
        "status": None,
        "difference": 0
    }
    if payment is None:
        check["status"] = "MISSING"
        check["difference"] = order["amount"]
    else:
        check["difference"] = abs(order["amount"] - payment["amount"])
        if order["amount"] == payment["amount"]:
            check["status"] = "OK"
        elif order["amount"] > payment["amount"]:
            check["status"] = "UNDERPAID"
        else:
            check["status"] = "OVERPAID"
    return check



def reconcile(orders, payments):
    results = []
    for order in orders:   
        payment = find_payment(order["id"], payments)
        results.append(check_payment(order, payment))
    return results

results = reconcile(orders, payments)

def calculate_statistics(results):
    statistics = {
        "TOTAL_ORDERS" : len(results),
        "CORRECT_PAYMENT" : 0,
        "PROBLEMATIC_ORDERS" : 0,
        "TOTAL_DISCREPANCIES" : 0,
        "PAYMENT_SUCCESS_RATE (%)" : 0,
    }
    for result in results:
        if result["status"] == "OK":
            statistics["CORRECT_PAYMENT"] += 1
        else:
            statistics["PROBLEMATIC_ORDERS"] += 1
        statistics["TOTAL_DISCREPANCIES"] += result["difference"]
    if len(results) > 0:
        statistics["PAYMENT_SUCCESS_RATE (%)"] = round(statistics["CORRECT_PAYMENT"]/len(results)*100,1)  
    return statistics

statistics = calculate_statistics(results)

def print_report(results, statistics):
    print("\033[34m  === RECONCILEHUB REPORT ===\033[0m")

    color = ""
    color_end = "\033[0m"

    for result in results:
        if result["status"] == "OK":
            color = "\033[32mORDER"
        elif result["status"] in ("OVERPAID", "UNDERPAID"):
            color = "\033[33mORDER"
        else:
            color = "\033[31mORDER"
        print(color, result["order_id"], result["status"], "| DIFFERENCE:", result["difference"],color_end)
    print("__________________")
    for key, value in statistics.items():
        print(f"{key}: {value}")
print_report(results, statistics)


