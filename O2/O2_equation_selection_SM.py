import random


def generate_equation(): 
    while True:
        a = random.randint(-9, 9)
        b = random.randint(-9, 9)
        c = random.randint(-9, 9)
        d = random.randint(-9, 9)

        if a == c:
            continue

        if (d - b) % (a - c) != 0:
            continue


        left_coef = f"{format_coefficient(a)}x" if a != 0 else ""
        left_const = format_constant(b, a)
        if left_const or left_coef:
            left = f"{left_coef} {left_const}"
        else:
            left = "0"

        right_coef = f"{format_coefficient(c)}x" if c != 0 else ""
        right_const = format_constant(d, c)
        if right_const or right_coef:
            right = f"{right_coef} {right_const}"
        else:
            right = "0"

        if left == "0" and right == "0":
            continue

        equation = f"{left} = {right}"
        solution = (d - b) // (a - c)
        return equation, solution

# Jeg gjorde det slik at 0x ikke vises, for moro skyld. Whitespaces blir i så fall ikke helt perfekt, men bra nok. 
# Jeg har tilsatt koeffisientsjekker i funksjonen over for å legge til rette for det.

def format_coefficient(coef): #den var pass i startkoden
    if coef == 1:
        return ""
    elif coef == -1:
        return "-"
    else:
        return str(coef)


def format_constant(const, coef): #den var pass i startkoden
    if coef == 0 and const > 0:
        return f"{const}"
    elif coef == 0 and const < 0:
        return f"-{abs(const)}"
    elif const > 0 and coef != 0:
        return f"+ {const}"
    elif const < 0:
        return f"- {abs(const)}"
    else:
        return ""


def generate_equations_for_students(students): #den var pass i startkoden
    collection = {}
    for student in students:
        collection[student] = {}
        collection[student]["equations"] = ["" for _ in range(4)]
        collection[student]["solutions"] = ["" for _ in range(4)]
        collection[student]["answers"] = ["" for _ in range(4)]

        for i in range(4):
            equation, solution = generate_equation() 
            # Her velger jeg å bruke indeksering i stedet for .append(), for å unngå at dict blir uendelig stor og repetitiv
            # i tilfelle en mulig annen main function eller klientkode vil kjøre funksjonen flere ganger.
            collection[student]["equations"][i] = equation
            collection[student]["solutions"][i] = solution
    return collection



def ask_student_questions(student_data):
    correct_answers = 0
    for i, equation in enumerate(student_data["equations"]):
        print(f"Solve the equation: {equation}")
        student_answer = int(input("Your answer: ")) #her måtte jeg skrive
        # Indeksering i stedet for .append() for samme grunn som over, pluss lettere sammenligning med riktig svar.
        student_data["answers"][i] = student_answer
        if student_answer == student_data["solutions"][i]:
            correct_answers += 1
    return correct_answers


def report_results(student_name, student_data, correct_answers):
    print(f"\nResults for {student_name}:")
    for i, equation in enumerate(student_data["equations"]):
        solution = student_data["solutions"][i]
        student_answer = student_data["answers"][i]
        print(f"Equation: {equation}")
        print(f"Correct answer: {solution}")
        print(f"Your answer: {student_answer}")
        if student_answer == solution:
            print("Correct!\n")
        else:
            print("Incorrect.\n")

    print(f"Total correct answers: {correct_answers} out of 4")


def main():
    students = ["John", "Maria", "Fredrick", "Sara", "Julia"]
    student_equations = generate_equations_for_students(students)

    print("Choose between ", students)
    student_name = input("Enter student name: ")
    if student_name not in student_equations:
        print("Student not found.")
        return

    correct_answers = ask_student_questions(student_equations[student_name])
    report_results(student_name, student_equations[student_name], correct_answers)


if __name__ == "__main__":
    main()
