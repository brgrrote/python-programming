# Define forbidden character strings for validation 
FORBIDDEN_NAME_CHARS = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
FORBIDDEN_EMAIL_CHARS = '!"\'#$%^&*()=+,<>/?;:[]{}\\' 

college_records = []      # List that will store every Student/Instructor

# Loop: repeats until the user says they are done adding people 
while True:

    # Ask for the type of individual that repeats until valid 
    while True:
        person_type = input("Are you a student or an instructor? ").strip()
        break
    print("Please enter 'student' or 'instructor'.")
    person_type = person_type.lower()

    # Ask for STUDENT information
    if person_type == 'student':

        while True:
            person_id = input("Student ID (7 digits or fewer): ").strip()
            break
        print("This field is required and must be a number with 7 or fewer digits.")

        while True:
            program = input("Program of study: ").stip()
            
            