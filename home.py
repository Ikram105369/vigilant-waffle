print("Binary to Decimal Converter")
print("Type 'exit' to quit.\n")

while True:
    binary = input("Enter your Binary: ")
    if binary.lower() == "exit":
        print("Goodbye!")
        break
    try:
        decimal = int(binary, 2)
        print("Decimal:", decimal, "\n")
    except ValueError:
        print("Invalid input. Please enter only 0s and 1s.\n")
