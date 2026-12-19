# Engineering Chemistry Programming Assignments

A beginner-friendly Python 3 project containing eight Engineering Chemistry
programming assignments for B.Tech CSE, Semester 1.

## Student Details

- **Name:** Shyam Singh
- **Class:** CSE Section C
- **Subject:** Engineering Chemistry
- **Course:** B.Tech CSE, Semester 1
- **Faculty:** Dr. Swati Dubey

## Project Introduction

This project contains menu-driven Python programs for Engineering Chemistry
assignments. Each program is beginner-friendly, uses functions, validates user
input, and can also be run independently. The main program provides a single
menu for all eight assignments.

The assignments cover water hardness, boiler-water softening, lubricant properties,
polymer classification, periodic properties and electronic configuration,
wavelength-to-frequency conversion, the Beer-Lambert law, and IR functional-group
identification.

## Assignment List

| No. | Assignment | What the program does |
|-----|------------|-----------------------|
| 1 | Water Analysis and Hardness Calculation | Calculates total hardness by EDTA titration, classifies hardness, and calculates temporary/permanent hardness when alkalinity is supplied. |
| 2 | Boiler Water Treatment and Softening | Calculates lime and soda requirements for a lime-soda analysis and compares Lime-Soda, Zeolite and Ion Exchange. |
| 3 | Lubricants and Their Properties | Calculates viscosity ratio and ASTM D2270 viscosity index, handles flash/fire/cloud/pour points, and compares two lubricants. |
| 4 | Polymer Classification and Identification | Stores and displays data for ten polymers, identifies type, monomers, properties, applications and biodegradability notes. |
| 5 | Periodic Properties and Electronic Configuration | Accepts an atomic number, displays the Aufbau configuration, period, block, valence electrons and classification, with a first-20 database. |
| 6 | Wavelength to Frequency Conversion | Converts wavelength in micrometres to frequency in Hz and wavenumber in cm^-1. |
| 7 | Beer-Lambert Law Calculator | Calculates concentration from absorbance, molar absorptivity and path length using `A = εcl`. |
| 8 | IR Functional Group Identification | Identifies probable IR functional groups from a peak value using reference ranges and handles unmatched peaks. |

## Features

- Interactive menu-driven `main.py` for all eight assignments.
- Each assignment also runs independently as its own `.py` file.
- Input validation for non-numeric values, zero/negative values and invalid menu choices.
- Beginner-friendly functions and comments.
- Consistent formatting and units.
- Documentation for every assignment, including theory, formulas, algorithms,
  Mermaid flowcharts, source code, test cases, sample output, conclusions and
  engineering applications.
- Standard library only; no third-party packages are required.

## Project Structure

```text
Engineering-Chemistry-Assignments/
├── README.md
├── main.py
├── assignment1.py
├── assignment2.py
├── assignment3.py
├── assignment4.py
├── assignment5.py
├── assignment6.py
├── assignment7.py
├── assignment8.py
├── requirements.txt
├── .gitignore
└── documentation/
    ├── Assignment1.md
    ├── Assignment2.md
    ├── Assignment3.md
    ├── Assignment4.md
    ├── Assignment5.md
    ├── Assignment6.md
    ├── Assignment7.md
    └── Assignment8.md
```

## Installation

1. Install Python 3.10 or newer from [python.org](https://www.python.org/).
2. Open a terminal in the project folder.
3. (Optional) Create and activate a virtual environment:

   Windows:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   `requirements.txt` contains no third-party packages; the project uses only
   the Python standard library.

## How to Run

Run the main menu:

```bash
python main.py
```

Select an assignment number from the menu. To run one assignment directly:

```bash
python assignment1.py
python assignment2.py
python assignment3.py
python assignment4.py
python assignment5.py
python assignment6.py
python assignment7.py
python assignment8.py
```

Each standalone program has its own menu. Choose the calculation option, enter
the requested values, and follow the prompts. Press Enter when asked to return
to the menu.

## Sample Outputs

### Assignment 1: Total hardness

Input: sample volume 25 mL, EDTA volume 20 mL, EDTA molarity 0.01 mol/L.

```text
Total hardness             : 800.72 ppm as CaCO3
Hardness classification    : Very hard
```

### Assignment 6: Wavelength conversion

Input: wavelength 2.5 micrometres.

```text
Frequency (c / lambda)            : 1.200000e+14 Hz
Wavenumber (1 / lambda)           : 4000.0000 cm^-1
```

### Assignment 8: IR functional group identification

Input: IR peak 1700 cm^-1.

```text
Probable functional group : C=O
Reference range           : 1650-1750 cm^-1
Sample value              : 1700 cm^-1
```

## Documentation

Each assignment has a Markdown file in `documentation/` with:

1. Problem statement
2. Objective
3. Chemistry theory
4. Formula used
5. Algorithm
6. Mermaid flowchart
7. Complete Python source code
8. Test cases with expected outputs and verification results
9. Sample execution output
10. Result and conclusion
11. Engineering applications

The documentation also states assumptions and limitations where the assignment
does not provide enough information.

## Notes and Assumptions

- Assignment 6 uses `c = 3.00 × 10^8 m/s` as specified. The exact speed of light
  would change only the last digits.
- Assignment 8 uses simplified teaching ranges. The C=O range is 1650-1750 cm^-1
  and includes the sample value 1700 cm^-1. O-H is 3200-3600 cm^-1 and C-H is
  2850-3000 cm^-1. IR bands can overlap; a match is a probable identification.
- Assignment 1 requires total alkalinity as CaCO3 to split temporary and permanent
  hardness. Without it, only total hardness is reported.
- Assignment 2 is a stoichiometric estimate, not a complete plant design.
- Assignment 3 implements ASTM D2270/ISO 2909-style viscosity-index equations.
  VI is empirical and is not a direct measure of lubricity or oxidation stability.
- Assignment 5 uses the Aufbau/Madelung order; real configurations can show
  exceptions such as Cr and Cu.

## GitHub Upload

Do not claim a repository URL until the repository has actually been created.
After creating a public repository, add, commit and push the project files using
Git, then copy the repository URL from GitHub. Email that URL to your faculty only
after the push is complete.

## License

Educational use for the stated B.Tech course. Add your preferred license if the
repository is intended for broader distribution.