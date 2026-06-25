# 1. First ask for age (idi thappakunda undali)
age = int(input("Please enter your age: "))

# 2. Continuing the program by asking for medical status
medical_condition = input("Do you have any medical conditions? (yes or no): ").strip().lower()

# Checking for valid responses
if medical_condition not in ['yes', 'no']:
    print("Invalid input. Please enter 'yes' or 'no'.")
else:
    # Logic using AND & OR operators
    if age >= 40 and medical_condition == 'yes':
        print("Medical clearance required before joining.")
    elif age < 40 or medical_condition == 'no':
        print("You can proceed with registration.")