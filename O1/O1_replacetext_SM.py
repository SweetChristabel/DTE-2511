

def main():
    file_name = input("Enter a filename: ")
    with open(file_name, "r", encoding="utf-8") as file: #her fungerer den innebygde feilhåndteringen mer enn bra nok. Programmet stopper hvis filen ikke kan leses.
        content = file.read()

    while True: #Spør inntil brukeren gir en streng som finnes i filen
        old_string = input("Enter the old string to be replaced: ")
        if old_string in content:
            break
        else:
            print("String not found in file!")

    new_string = input("Enter the new string to replace the old string: ")
    new_content = content.replace(old_string, new_string)
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(new_content)

if __name__ == "__main__":
    main()