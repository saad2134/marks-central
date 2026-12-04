import statistics
from data_handler import load_data, save_data

def enter_marks(students):
    #keep asking for student name, error if blank
    while True:
        name = input("\nEnter student name: ").strip()
        
        if name:
            break

        print("Student name cannot be blank. Please try again.")
    
    #keep asking for student name, error if blank and non-numeric marks
    while True:
        marks_input = input("Enter marks separated by spaces: ").strip()

        if not marks_input:
            print("Marks cannot be blank. Please try again.")
            continue

        try:
            marks = [float(mark) for mark in marks_input.split()]
        except ValueError:
            print("Please enter numbers only, separated by spaces.")
            continue

        break
        
    # Add the student and their marks to the dictionary and save the data
    students[name] = [float(mark) for mark in marks]
        
    #save the data to the file
    save_data(students)
    print(f"Marks entered for {name}.\n")

def remove_student(students):
    name = input("\nEnter student name to remove: ")
    if name in students:
        del students[name]
        save_data(students)
        print(f"\n{name} has been removed from the system.\n")
    else:
        print("\nStudent not found!\n")

def calculate_average(students):
    if not students:
        print("\nNo students in the system.\n")
        return
    
    for name, marks in students.items():
        avg = statistics.mean(marks)
        print(f"\n{name}'s average marks: {avg:.2f}")
    print()
