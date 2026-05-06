# ASCII Value Checker - Complete Program


print("ASCII Value Checker")

print("=" * 40)

 
# Get input

char = input("Enter a single character: ")

 
# Validate input

if type(char) is str and len(char) == 1:

    # Get ASCII value

    ascii_val = ord(char)

    

    # Display results

    print(f"\nCharacter: '{char}'")

    print(f"ASCII Value: {ascii_val}")

    

    # Identify type

    print("\nCharacter Type: ", end="")

    if ascii_val >= 65 and ascii_val <= 90:

        print("It's an uppercase letter")

    elif ascii_val >= 97 and ascii_val <= 122:

        print("It's a lowercase letter")

    elif ascii_val >= 48 and ascii_val <= 57:

        print("It's a digit")

    elif ascii_val == 32:

        print("It's a space")

    else:

        print("It's a special Character")

else:

    print("\nError: Please enter exactly ONE character!")