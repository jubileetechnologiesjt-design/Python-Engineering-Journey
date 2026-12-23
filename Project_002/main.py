print("Welcome to Project_002: An ID Generator")
print("We will generate a unique ID for you based on your input.")
print("")
while True:
    print("Which type of ID do you want:")
    print("1. - Student ID")
    print("2. - Staff ID")
    print("3. - Customer ID")
    print("4. - Company ID")
    print("5. - Membership ID")
    print("6. - Event ID")
    number = input("Please enter the number corresponding to your choice: ")

    if number == "1":
        print("You have selected Student ID.")
        school_name = input("Please enter the name of your school: ")
        full_name = input("Please enter your full name: ")
        date_of_birth = input("Please enter your date of birth (YYYY-MM-DD): ")
        print(f"Generated Student ID: {school_name[0]}{school_name[1]}{school_name[2]}-{full_name[0]}{full_name[1]}{full_name[-1]}")
        print(f"{full_name} confirm if the information below is correct:")
        print(f"School Name: {school_name}")
        print(f"Full Name: {full_name}")
        print(f"Date of Birth: {date_of_birth}")
        print("")
        print("If the information is correct, press 'Y' to confirm or 'N' to re-enter the information.")
        
        if input().strip().upper() == 'Y':
            print("Information confirmed. Your Student ID has been generated.")
        elif input().strip().upper() == 'N':
            print("Please re-enter the information.")
        else:
            print("Invalid input. Please try again.")    
            continue
        # Code to generate Student ID
        break
    elif number == "2":
        print("You have selected Staff ID.")
        while True:
            department_name = input("Please enter the name of your department: ")
            full_name = input("Please enter your full name: ")
            print(f"Generated Staff ID: {department_name[0]}{department_name[1]}{department_name[2]}-{full_name[0]}{full_name[1]}")
            print(f"{full_name} confirm if the information below is correct:")
            print(f"Department Name: {department_name}")
            print(f"Full Name: {full_name}")
            print("")
            print("If the information is correct, press 'Y' to confirm or 'N' to re-enter the information.")
        
            if input().strip().upper() == 'Y':
                print("Information confirmed. Your Staff ID has been generated.")
                break
            elif input().strip().upper() == 'N':
                print("Please re-enter the information.")
                break
            else:
                print("Invalid input. Please try again.")
                break
        # Code to generate Staff ID
        break
    elif number == "3":
        print("You have selected Customer ID.")
        location = input("Please enter your location: ")
        full_name = input("Please enter your full name: ")
        print(f"Generated Customer ID: {location[0]}{location[1]}{location[2]}-{full_name[-1]}{full_name[-2]}{full_name[-3]}")
        print(f"{full_name} confirm if the information below is correct:")
        print(f"Location: {location}")
        print(f"Full Name: {full_name}")
        print("")
        print("If the information is correct, press 'Y' to confirm or 'N' to re-enter the information.")
        
        if input().strip().upper() == 'Y':
            print("Information confirmed. Your Customer ID has been generated.")
        elif input().strip().upper() == 'N':
            print("Please re-enter the information.")
        else:
            print("Invalid input. Please try again.")    
            continue
        # Code to generate Customer ID
        break
    elif number == "4":
        print("You have selected Company ID.")
        company_name = input("Please enter the name of your company: ")
        full_name = input("Please enter your full name: ")
        print(f"Generated Company ID: {company_name[0]}{company_name[1]}{company_name[2]}-{full_name[0]}{full_name[1]}")
        print(f"{full_name} confirm if the information below is correct:")
        print(f"Company Name: {company_name}")
        print(f"Full Name: {full_name}")
        # Code to generate Company ID
        break
    elif number == "5":
        print("You have selected Membership ID.")
        full_name = input("Please enter your full name: ")
        print(f"Generated Membership ID: {full_name[0]}{full_name[1]}{full_name[2]}")
        print(f"{full_name} confirm if the information below is correct:")
        print(f"Full Name: {full_name}")
        # Code to generate Membership ID
        break
    elif number == "6":
        print("You have selected Event ID.")
        event_name = input("Please enter the name of the event: ")
        full_name = input("Please enter your full name: ")
        print(f"Generated Event ID: {event_name[0]}{event_name[1]}{event_name[2]}-{full_name[0]}{full_name[1]}")
        print(f"{full_name} confirm if the information below is correct:")
        print(f"Event Name: {event_name}")
        print(f"Full Name: {full_name}")
        # Code to generate Event ID
        break
    else:
        print("Invalid choice. Please try again.")