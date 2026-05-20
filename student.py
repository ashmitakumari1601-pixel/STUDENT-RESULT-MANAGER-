student={}


while True:
    print("1. Add students")
    print("2.view students")
    print("3.check Results")
    print("4. Exit")

    choice=int(input("Enter your choice: "))
    # Add students
    if choice==1:
        name=input("Enter student name: ")
        marks=int(input("Enter student marks: "))
        student[name]=marks
        print("Student added successfully!")
    # View students
    elif choice==2:

        if not student:
            print("No students found.")
        else:
            print("Student Name\tMarks")
            for name, marks in student.items():
                print(name ," ",marks)
        
    # Check results
    elif choice==3:
        if not student:
            print("No students found.")
        else:
           name=input("Enter student name to check results: ")
        if name in student:
            marks=student[name]
        if marks>=90:
             print("Grade: A \n Excellent performance!")
        elif marks>=80:
            print("Grade: B \n Good performance!")
        elif marks>=70:
            print("Grade: C \n Satisfactory performance!")
        elif marks>=60:
            print("Grade: D \n Needs improvement!")
        else:
            print("Grade: F \n Failed. Better luck next time!")
    # Exit    
    elif choice==4:
        print("Exiting the program. Goodbye!")
        break;
    else:        
        print("Invalid choice. Please try again.")