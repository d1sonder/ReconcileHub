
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
def print_report(results):

    print("\033[34m  === RECONCILEHUB REPORT ===\033[0m")
    correct_payments = 0
    problematic_payments = 0
    differences = 0
    for result in results:
        if result["status"] == "OK":
            print("\033[32mORDER ", result["order_id"], result["status"], "| DIFFERENCE:", result["difference"],"\033[0m")
            correct_payments += 1
        elif result["status"] in ("OVERPAID", "UNDERPAID"):
            print("\033[33mORDER ", result["order_id"], result["status"], "| DIFFERENCE:", result["difference"], "\033[0m")
            problematic_payments += 1
        else:
            print("\033[31mORDER ", result["order_id"], result["status"], "| DIFFERENCE:", result["difference"], "\033[0m")
            problematic_payments += 1
        differences += result["difference"]

    print("___________________")
    print("TOTAL ORDERS: ", len(results))
    print("CORRECT PAYMENT: ", correct_payments)
    print("PROBLEMATIC ORDERS: ", problematic_payments)
    print("TOTAL DISCREPANCIES: ", differences)
    print("PAYMENT SUCCESS RATE: ", correct_payments/len(results)*100,"%")
print_report(results)


