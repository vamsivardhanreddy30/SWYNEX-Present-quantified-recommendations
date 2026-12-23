import csv
import pandas as pd

def valid_sales(sales):
    return sales > 0

def price_gain(sales, increase):
    return sales * increase

tests = [
    ("T01 Normal", price_gain(190450, 0.01), 1904.50),
    ("T02 Empty", len(pd.DataFrame()), 0),
    ("T03 Invalid sales", valid_sales(-100), False)
]

with open("validation-results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])

    for name, observed, expected in tests:
        test_id, case = name.split(" ", 1)
        status = "PASS" if observed == expected else "FAIL"

        writer.writerow([
            test_id, case, expected,
            observed, status, "validation.py"
        ])

        print(name, status)

print("Validation CSV saved")