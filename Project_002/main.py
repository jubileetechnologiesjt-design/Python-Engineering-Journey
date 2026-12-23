print("Welcome to Project_002: An ID Generator")
print("We will generate a unique ID for you based on your input.")
print("")
while True:
    print("")
    print("1. Student ID")
    print("2. Employee ID")
    print("3. Meeting ID")
    print("4. Event ID")
    print("5. Exit")
    choice = input("Please select an option (1-5): ")

    if choice == '1':
        while True:
            name = input("Enter your full name: ").upper().strip()
            class_name = input("Enter your Class, Department or Grade: ").upper().strip()
            student_id = f"STU-{name[:2]}-{class_name[:2]}-{len(name)}"
            print("Confirm if the following details are correct:")
            print(f"Name: {name}")
            print(f"Class/Department/Grade: {class_name}")
            confirm = input("Are these details correct? (yes/no): ").lower().strip()
            if confirm == 'yes':
                print(f"Generating Student ID for {name}...")
                print("=" * 40)
                print(f"Name: {name}")
                print(f"Class/Department/Grade: {class_name}")
                print(f"Student ID: {student_id}")
                print("=" * 40)
                break
            elif confirm == 'no':
                print("Let's try again.")
                continue
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
                continue
        
    elif choice == '2':
        while True:
            name = input("Enter your full name: ").upper().strip()
            section_name = input("Enter your Department or Section: ").upper().strip()
            employee_id = f"EMP-{name[:2]}-{section_name[:2]}-{len(name)}"
            print("Confirm if the following details are correct:")
            print(f"Name: {name}")
            print(f"Department/Section: {section_name}")
            confirm = input("Are these details correct? (yes/no): ").lower().strip()
            if confirm == 'yes':
                print(f"Generating Employee ID for {name}...")
                print("=" * 40)
                print(f"Name: {name}")
                print(f"Department/Section: {section_name}")
                print(f"Employee ID: {employee_id}")
                print("=" * 40)
                break
            elif confirm == 'no':
                print("Let's try again.")
                continue
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
                continue

    elif choice == '3':
        while True:
            meeting_name = input("Enter the Meeting Name: ").upper().strip()
            meeting_date = input("Enter the Meeting Date (YYYY-MM-DD): ").strip()
            meeting_id = f"MEET-{meeting_name[:2]}-{meeting_date.replace('-', '')}"
            print("Confirm if the following details are correct:")
            print(f"Meeting Name: {meeting_name}")
            print(f"Meeting Date: {meeting_date}")
            confirm = input("Are these details correct? (yes/no): ").lower().strip()
            if confirm == 'yes':
                print(f"Generating Meeting ID for {meeting_name}...")
                print("=" * 40)
                print(f"Meeting Name: {meeting_name}")
                print(f"Meeting Date: {meeting_date}")
                print(f"Meeting ID: {meeting_id}")
                print("=" * 40)
                break
            elif confirm == 'no':
                print("Let's try again.")
                continue
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
                continue

    elif choice == '4':
        while True:
            event_name = input("Enter the Event Name: ").upper().strip()
            event_date = input("Enter the Event Date (YYYY-MM-DD): ").strip()
            event_id = f"EVNT-{event_name[:2]}-{event_date.replace('-', '')}"
            print("Confirm if the following details are correct:")
            print(f"Event Name: {event_name}")
            print(f"Event Date: {event_date}")
            confirm = input("Are these details correct? (yes/no): ").lower().strip()
            if confirm == 'yes':
                print(f"Generating Event ID for {event_name}...")
                print("=" * 40)
                print(f"Event Name: {event_name}")
                print(f"Event Date: {event_date}")
                print(f"Event ID: {event_id}")
                print("=" * 40)
                break
            elif confirm == 'no':
                print("Let's try again.")
                continue
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
                continue    

    elif choice == '5':
        print("Thank you for using Project_002: An ID Generator. Goodbye!")
        break

    else:
        print("Invalid choice. Please select a valid option (1-5).")
        continue