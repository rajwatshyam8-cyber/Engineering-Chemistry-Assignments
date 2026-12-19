"""
Engineering Chemistry Programming Assignments
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey

Interactive menu for Assignments 1-8.
Each assignment can also be run directly, for example:
    python assignment1.py
"""

import assignment1
import assignment2
import assignment3
import assignment4
import assignment5
import assignment6
import assignment7
import assignment8


ASSIGNMENTS = [
    ("1", "Assignment 1: Water Analysis and Hardness Calculation", assignment1.run),
    ("2", "Assignment 2: Boiler Water Treatment and Softening", assignment2.run),
    ("3", "Assignment 3: Lubricants and Their Properties", assignment3.run),
    ("4", "Assignment 4: Polymer Classification and Identification", assignment4.run),
    ("5", "Assignment 5: Periodic Properties and Electronic Configuration", assignment5.run),
    ("6", "Assignment 6: Wavelength to Frequency Conversion", assignment6.run),
    ("7", "Assignment 7: Beer-Lambert Law Calculator", assignment7.run),
    ("8", "Assignment 8: IR Functional Group Identification", assignment8.run),
]


def show_header():
    print("\n" + "=" * 74)
    print("ENGINEERING CHEMISTRY PROGRAMMING ASSIGNMENTS")
    print("Student: Shyam Singh | Class: CSE Section C")
    print("Faculty: Dr. Swati Dubey")
    print("=" * 74)


def run():
    """Display the main menu and run the selected assignment."""
    while True:
        show_header()
        print("1. Assignment 1: Water Analysis and Hardness Calculation")
        print("2. Assignment 2: Boiler Water Treatment and Softening")
        print("3. Assignment 3: Lubricants and Their Properties")
        print("4. Assignment 4: Polymer Classification and Identification")
        print("5. Assignment 5: Periodic Properties and Electronic Configuration")
        print("6. Assignment 6: Wavelength to Frequency Conversion")
        print("7. Assignment 7: Beer-Lambert Law Calculator")
        print("8. Assignment 8: IR Functional Group Identification")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()
        if choice == "9":
            print("\nThank you for using the Engineering Chemistry Assignments.")
            break
        if choice in {item[0] for item in ASSIGNMENTS}:
            for key, title, function in ASSIGNMENTS:
                if key == choice:
                    print(f"\nRunning {title}...")
                    function()
                    break
        else:
            print("\n[Error] Invalid choice. Please enter 1-9.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Goodbye.")