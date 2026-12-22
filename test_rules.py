from rules import can_create, order_status

# Format: ((people, total_sar), expected result), # TC number
LIMIT_CASES = [
    ((4, 150), True),  # starter example
    ((6,100), True), # TC1
    ((6,99), False) #TC2
]

# Format: ((total_sar,), expected result), # TC number
SPECIAL_CASES = [
    ((50,), "on_hold"),  # starter example
    ((99,),"on_hold"),#TC3
    ((100,),"ready") #TC4
]


def run():
    failed = 0
    for inputs, expected in LIMIT_CASES:
        got = can_create(*inputs)
        status = "PASS" if got == expected else "FAIL"
        failed += status == "FAIL"
        print(status, "can_create", inputs, "expected", expected, "got", got)
    for inputs, expected in SPECIAL_CASES:
        got = order_status(*inputs)
        status = "PASS" if got == expected else "FAIL"
        failed += status == "FAIL"
        print(status, "order_status", inputs, "expected", expected, "got", got)
    print("Failed:", failed)


if __name__ == "__main__":
    run()
