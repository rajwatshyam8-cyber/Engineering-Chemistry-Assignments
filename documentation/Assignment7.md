# Assignment 7: Beer-Lambert Law Calculator


Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
Subject: Engineering Chemistry
Course: B.Tech CSE, Semester 1


## 1. Problem Statement

To accept absorbance, molar absorptivity and path length, calculate concentration
using A = epsilon c l, display the calculation and interpretation, and handle
invalid inputs.

## 2. Objective

To implement the Beer-Lambert relationship, explain its units and assumptions, and
interpret spectrophotometric concentration results.

## 3. Chemistry Theory

The Beer-Lambert law states that absorbance is proportional to concentration and
path length for a monochromatic beam in a dilute, homogeneous solution:

    A = epsilon c l

Absorbance is dimensionless, molar absorptivity epsilon has units of
L mol^-1 cm^-1, concentration c is in mol/L, and path length l is in cm. The law
is empirical and is most reliable within the instrument's linear range.

## 4. Formula Used

c = A / (epsilon x l)

Units:
    A = dimensionless
    epsilon = L mol^-1 cm^-1
    l = cm
    c = mol/L

The program also displays the result in mmol/L.

## 5. Algorithm (Step by Step)

1. Start the program and display the Assignment 7 menu.
2. Choose calculation or formula/assumptions display, or exit.
3. For calculation, read and validate absorbance (non-negative).
4. Read and validate molar absorptivity (greater than zero).
5. Read and validate path length (greater than zero).
6. Calculate c = A / (epsilon x l).
7. Display the input values, substituted calculation, concentration in mol/L and
   mmol/L, and an interpretation.
8. Return to the menu or exit.

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display main menu/]
    B --> C{Choice?}
    C -->|1| D[/Read A, epsilon and l/]
    D --> E{Valid values?}
    E -->|No| F[/Display error/]
    F --> B
    E -->|Yes| G[/Calculate c = A / (epsilon * l)/]
    G --> H[/Display calculation and interpretation/]
    H --> I([Return to menu])
    C -->|2| J[/Display formula and assumptions/]
    J --> I
    C -->|3| K([End])
    I --> B
```

## 7. Complete Python Source Code

The complete source is also available in the project file `assignment7.py`.

```python
"""
Assignment 7: Beer-Lambert Law Calculator
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""


def read_float(prompt, minimum=None, allow_zero=True):
    """Read a floating-point value and keep asking until it is valid."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  [Error] Please enter a valid number (for example, 0.5).")
            continue

        if minimum is not None:
            if allow_zero:
                if value < minimum:
                    print(f"  [Error] The value must be greater than or equal to {minimum}.")
                    continue
            else:
                if value <= minimum:
                    print(f"  [Error] The value must be greater than {minimum}.")
                    continue
        return value


def pause():
    """Wait for the user before returning to the menu."""
    input("\nPress Enter to return to the menu...")


def calculate_concentration(absorbance, molar_absorptivity, path_length):
    """
    Calculate concentration using Beer-Lambert law:

        A = epsilon * c * l
        c = A / (epsilon * l)

    absorbance is dimensionless, molar_absorptivity is in L mol^-1 cm^-1,
    and path_length is in cm. The result is in mol/L.
    """
    return absorbance / (molar_absorptivity * path_length)


def interpret_absorbance(absorbance):
    """Provide a practical interpretation of the absorbance value."""
    if absorbance == 0:
        return "Absorbance is zero; no detectable absorption at this wavelength."
    if absorbance < 0.1:
        return "Very low absorbance; the signal may be close to instrument noise."
    if absorbance <= 1.0:
        return "Absorbance is usually within the reliable linear range of a spectrophotometer."
    return "High absorbance; the measurement may be outside the most reliable linear range."


def show_calculation(absorbance, molar_absorptivity, path_length, concentration):
    """Display the Beer-Lambert calculation and interpretation."""
    print("\n" + "=" * 74)
    print("BEER-LAMBERT LAW CALCULATION")
    print("=" * 74)
    print(f"Absorbance (A)                 : {absorbance:.4f} (dimensionless)")
    print(f"Molar absorptivity (epsilon)   : "
          f"{molar_absorptivity:.4f} L mol^-1 cm^-1")
    print(f"Path length (l)                : {path_length:.4f} cm")
    print(f"Concentration (c)              : "
          f"{concentration:.6e} mol/L")
    print(f"Concentration in mmol/L        : "
          f"{concentration * 1000:.6e} mmol/L")

    print("\nCalculation:")
    print("  A = epsilon * c * l")
    print("  c = A / (epsilon * l)")
    print(f"  c = {absorbance:.4f} / "
          f"({molar_absorptivity:.4f} x {path_length:.4f})")
    print(f"  c = {concentration:.6e} mol/L")

    print("\nInterpretation:")
    print(f"  * {interpret_absorbance(absorbance)}")
    print("  * The calculation assumes a dilute, homogeneous solution, a")
    print("    monochromatic beam, and no chemical scattering or interactions.")
    print("  * The Beer-Lambert law is empirical and can deviate at high")
    print("    concentration, high absorbance, stray light or fluctuating")
    print("    instrument conditions.")
    print("  * Confirm the result against a calibration curve or standard")
    print("    solution before using it for quantitative work.")


def single_calculation():
    """Calculate concentration for one set of inputs."""
    print("\n--- BEER-LAMBERT CONCENTRATION CALCULATION ---")
    absorbance = read_float("Absorbance (A, dimensionless): ",
                           minimum=0, allow_zero=True)
    epsilon = read_float("Molar absorptivity (epsilon, L mol^-1 cm^-1): ",
                        minimum=0, allow_zero=False)
    path_length = read_float("Path length (l, cm): ",
                            minimum=0, allow_zero=False)

    concentration = calculate_concentration(absorbance, epsilon, path_length)
    show_calculation(absorbance, epsilon, path_length, concentration)
    pause()


def show_formula():
    """Display the formula, units and assumptions."""
    print("\n" + "=" * 74)
    print("BEER-LAMBERT LAW: FORMULA AND ASSUMPTIONS")
    print("=" * 74)
    print("""
Beer-Lambert law:

    A = epsilon * c * l

where:
    A = absorbance (dimensionless)
    epsilon = molar absorptivity (L mol^-1 cm^-1)
    c = concentration (mol/L)
    l = path length (cm)

Rearranged for concentration:

    c = A / (epsilon * l)

The law assumes:
  * The solution is dilute and homogeneous.
  * The incident light is monochromatic.
  * Absorbance is proportional to concentration over the linear range.
  * There is no scattering, chemical association or refractive-index
    change that affects the measured absorbance.

Limitations:
  * Deviations can occur at high concentration because of interactions
    between solute molecules, changes in refractive index, or stray light.
  * High absorbance values may exceed the instrument's linear range.
  * The molar absorptivity is wavelength- and solvent-dependent.
  * The path length must be known accurately (for example, a 1 cm cuvette).
""")


def run():
    """Interactive menu for Assignment 7."""
    while True:
        print("\n" + "=" * 74)
        print("ASSIGNMENT 7: BEER-LAMBERT LAW CALCULATOR")
        print("=" * 74)
        print("1. Calculate concentration from absorbance")
        print("2. Show formula, units and assumptions")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            single_calculation()
        elif choice == "2":
            show_formula()
            pause()
        elif choice == "3":
            print("\nExiting Assignment 7. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 7.")
```

## 8. Test Cases

Minimum three test cases are provided. Each test case was executed with the
program; the verification result is shown.

['### Test 1: TC1: Standard 1 cm calculation\n\n**Input sequence:**\n\n```text\n1\n0.5\n1000\n1\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\n5.000000e-04 mol/L\n0.5000 / (1000.0000 x 1.0000)```\n\n**Verification:** PASS\n', '### Test 2: TC2: Higher absorptivity\n\n**Input sequence:**\n\n```text\n1\n1.2\n25000\n1\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\n4.800000e-05 mol/L```\n\n**Verification:** PASS\n', '### Test 3: TC3: Invalid zero absorptivity recovery\n\n**Input sequence:**\n\n```text\n1\n0.5\n0\n2\n1\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\n[Error] The value must be greater than 0.\n2.0000 L mol^-1 cm^-1```\n\n**Verification:** PASS\n']

## 9. Sample Output

The following is an actual run using the sample input for this assignment.

```text

==========================================================================
ASSIGNMENT 7: BEER-LAMBERT LAW CALCULATOR
==========================================================================
1. Calculate concentration from absorbance
2. Show formula, units and assumptions
3. Exit
Enter your choice (1-3): 
--- BEER-LAMBERT CONCENTRATION CALCULATION ---
Absorbance (A, dimensionless): Molar absorptivity (epsilon, L mol^-1 cm^-1): Path length (l, cm): 
==========================================================================
BEER-LAMBERT LAW CALCULATION
==========================================================================
Absorbance (A)                 : 0.5000 (dimensionless)
Molar absorptivity (epsilon)   : 1000.0000 L mol^-1 cm^-1
Path length (l)                : 1.0000 cm
Concentration (c)              : 5.000000e-04 mol/L
Concentration in mmol/L        : 5.000000e-01 mmol/L

Calculation:
  A = epsilon * c * l
  c = A / (epsilon * l)
  c = 0.5000 / (1000.0000 x 1.0000)
  c = 5.000000e-04 mol/L

Interpretation:
  * Absorbance is usually within the reliable linear range of a spectrophotometer.
  * The calculation assumes a dilute, homogeneous solution, a
    monochromatic beam, and no chemical scattering or interactions.
  * The Beer-Lambert law is empirical and can deviate at high
    concentration, high absorbance, stray light or fluctuating
    instrument conditions.
  * Confirm the result against a calibration curve or standard
    solution before using it for quantitative work.

Press Enter to return to the menu...
==========================================================================
ASSIGNMENT 7: BEER-LAMBERT LAW CALCULATOR
==========================================================================
1. Calculate concentration from absorbance
2. Show formula, units and assumptions
3. Exit
Enter your choice (1-3): 
Exiting Assignment 7. Thank you.

```

## 10. Result and Conclusion

The calculator correctly applies c = A / (epsilon l). For A = 0.5,
epsilon = 1000 L mol^-1 cm^-1 and l = 1 cm, the concentration is
5.000000e-04 mol/L. A second case with A = 1.2 and epsilon = 25000 gives
4.800000e-05 mol/L. Zero absorptivity is rejected and valid input is re-read.
The program displays the calculation, units and Beer-Lambert limitations.

## 11. Engineering Applications

UV-Vis spectrophotometry, quantitative chemical analysis, environmental
monitoring, pharmaceutical assays, biochemical assays, and quality control of
colored or absorbing solutions.

---

## Notes and Assumptions

The solution must be dilute and homogeneous, the light must be monochromatic, and
the analyte must not scatter or interact chemically. Absorbance is proportional to
concentration only within the linear range. High absorbance, stray light, refractive-
index changes and instrument drift can cause deviations. The molar absorptivity is
wavelength- and solvent-dependent. The calculation is not a substitute for a
calibration curve or standard addition.

## Files

- `assignment7.py`: runnable Python program.
- `main.py`: menu-driven launcher for all assignments.
- This document: problem statement, theory, formulas, algorithm, flowchart,
  source code, test cases, sample output, result and applications.
