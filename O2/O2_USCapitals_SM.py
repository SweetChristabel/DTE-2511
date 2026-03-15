with open ("USCapitals.txt", "r") as file:
    content = {}
    for line in file:
        state, capital = line.strip().split(",")
        content[state] = capital

while True:
    state = input("Please enter a US state, Q to quit: ").title()

    if state in content:
        print(f"The capital of {state} is {content[state]}")
    elif state == "Q":
        break
    else:
        print(f"No state named {state} found")