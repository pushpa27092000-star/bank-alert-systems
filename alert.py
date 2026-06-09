ALERT_THRESHOLD = 500

def check_withdrawal(amount):
    if amount > ALERT_THRESHOLD:
        print(f"ALERT: Large withdrawal of ${amount} detected!")
    else:
        print(f"Withdrawal of ${amount} processed.")