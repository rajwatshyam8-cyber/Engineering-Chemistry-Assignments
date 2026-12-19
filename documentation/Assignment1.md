# Assignment 1: Water Analysis and Hardness Calculation


Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
Subject: Engineering Chemistry
Course: B.Tech CSE, Semester 1


## 1. Problem Statement

To calculate the total hardness of a water sample by EDTA titration, classify the
hardness, and calculate temporary (carbonate) and permanent (non-carbonate) hardness
when total alkalinity is available. The program must accept the sample volume, EDTA
volume and EDTA molarity, display hardness in ppm as CaCO3, and classify the water.

## 2. Objective

To understand and implement the EDTA titration method for water hardness, apply the
CaCO3 equivalent calculation, classify the result, and demonstrate how total
alkalinity can be used to separate temporary and permanent hardness.

## 3. Chemistry Theory

EDTA (ethylenediaminetetraacetic acid) is a chelating agent. It forms a stable
1:1 complex with Ca2+ and Mg2+ under suitable buffer conditions. One mole of EDTA
therefore reacts with one mole of Ca2+ or Mg2+. The titre is expressed as a mass of
CaCO3 equivalent using the molar mass of CaCO3 (100.09 g/mol).

Total hardness is the sum of calcium and magnesium hardness. Temporary (carbonate)
hardness is caused by Ca/Mg bicarbonates; permanent (non-carbonate) hardness is
caused by Ca/Mg chlorides and sulfates. A common relationship is:

    temporary hardness = min(total hardness, total alkalinity as CaCO3)
    permanent hardness = total hardness - temporary hardness

This relationship is used when a separate alkalinity measurement is supplied.

## 4. Formula Used

Total hardness (ppm as CaCO3):

    H = (V_EDTA x M_EDTA x 100.09 x 1000) / V_sample

where:
    V_EDTA  = volume of EDTA used (mL)
    M_EDTA  = molarity of EDTA (mol/L)
    V_sample = volume of water sample (mL)
    100.09  = molar mass of CaCO3 (g/mol)

Temporary and permanent hardness:

    Temporary = min(Total, Alkalinity as CaCO3)
    Permanent = Total - Temporary

Percentages:
    % temporary = (Temporary / Total) x 100
    % permanent = (Permanent / Total) x 100

## 5. Algorithm (Step by Step)

1. Start the program and display the Assignment 1 menu.
2. Choose quick total hardness or full analysis.
3. Read and validate the sample volume (must be greater than zero).
4. Read and validate the EDTA volume (must be greater than zero).
5. Read and validate the EDTA molarity (must be greater than zero).
6. Calculate total hardness using the EDTA formula.
7. Classify the hardness using the chosen ppm scale.
8. For full analysis, read and validate total alkalinity as CaCO3.
9. Calculate temporary hardness as the smaller of total hardness and alkalinity.
10. Calculate permanent hardness as total minus temporary.
11. Calculate temporary and permanent percentages.
12. Display the report, including a sum check.
13. Return to the menu or exit.

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display main menu/]
    B --> C{Choice?}
    C -->|1| D[/Read sample volume, EDTA volume and molarity/]
    D --> E[/Calculate total hardness as ppm CaCO3/]
    E --> F[/Classify water hardness/]
    F --> G[/Display total hardness report/]
    G --> H([Return to menu])
    C -->|2| I[/Read sample, EDTA, molarity and alkalinity/]
    I --> J[/Calculate temporary and permanent hardness/]
    J --> G
    C -->|3| K[/Display theory, formula and assumptions/]
    K --> H
    C -->|4| L([End])
    H --> B
```

## 7. Complete Python Source Code

The complete source is also available in the project file `assignment1.py`.

```python
"""
Assignment 1: Water Analysis and Hardness Calculation
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

CA_CO3_MOLAR_MASS = 100.09  # g/mol


def read_float(prompt, minimum=None, allow_zero=True):
    """Read a floating-point value and keep asking until it is valid."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  [Error] Please enter a valid number (for example, 25).")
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


def calculate_total_hardness(sample_volume_ml, edta_volume_ml, edta_molarity):
    """
    Calculate total hardness as mg/L (ppm) of CaCO3.

    EDTA reacts with Ca2+ and Mg2+ in a 1:1 mole ratio.
    ppm = (V_EDTA x M_EDTA x 100.09 x 1000) / V_sample
    where all volumes are in mL and M_EDTA is in mol/L.
    """
    return (
        edta_volume_ml
        * edta_molarity
        * CA_CO3_MOLAR_MASS
        * 1000
        / sample_volume_ml
    )


def classify_hardness(ppm):
    """Classify water using the common mg/L CaCO3 scale."""
    if ppm < 75:
        return "Soft"
    if ppm < 150:
        return "Moderately hard"
    if ppm < 300:
        return "Hard"
    return "Very hard"


def split_hardness(total_hardness, alkalinity_as_caco3):
    """
    Split total hardness into temporary (carbonate) and permanent (non-carbonate).

    Carbonate (temporary) hardness is taken as the smaller of total hardness
    and total alkalinity (both expressed as CaCO3). Permanent hardness is
    the remainder. This is the standard carbonate-hardness relationship.
    """
    if total_hardness <= 0:
        return 0.0, 0.0
    temporary = min(total_hardness, alkalinity_as_caco3)
    permanent = total_hardness - temporary
    return temporary, permanent


def percentage(part, whole):
    """Return a percentage, or 0 when the whole is zero."""
    if whole == 0:
        return 0.0
    return part / whole * 100


def show_hardness_report(sample_volume_ml, edta_volume_ml, edta_molarity,
                         alkalinity_as_caco3=None):
    """Display a complete hardness report."""
    total = calculate_total_hardness(
        sample_volume_ml, edta_volume_ml, edta_molarity
    )
    classification = classify_hardness(total)

    print("\n" + "=" * 68)
    print("WATER HARDNESS REPORT")
    print("=" * 68)
    print(f"Sample volume              : {sample_volume_ml:.2f} mL")
    print(f"EDTA volume used           : {edta_volume_ml:.2f} mL")
    print(f"EDTA molarity              : {edta_molarity:.4f} mol/L")
    print(f"Total hardness             : {total:,.2f} ppm as CaCO3")
    print(f"Hardness classification    : {classification}")

    if alkalinity_as_caco3 is None:
        print("\nTemporary/permanent split: not calculated.")
        print("Reason: total alkalinity was not supplied. A separate")
        print("alkalinity measurement is required to split the hardness.")
    else:
        temporary, permanent = split_hardness(total, alkalinity_as_caco3)
        print("\nHardness distribution (as CaCO3):")
        print(f"  Temporary (carbonate)    : {temporary:,.2f} ppm "
              f"({percentage(temporary, total):.2f}% of total)")
        print(f"  Permanent (non-carbonate): {permanent:,.2f} ppm "
              f"({percentage(permanent, total):.2f}% of total)")
        print(f"  Sum check                : "
              f"{temporary + permanent:,.2f} ppm")

        if alkalinity_as_caco3 > total:
            print("\nNote: alkalinity is greater than total hardness.")
            print("Temporary hardness is limited to total hardness;")
            print("the excess alkalinity is not part of this water's hardness.")


def quick_analysis():
    """Calculate total hardness only."""
    print("\n--- QUICK TOTAL HARDNESS CALCULATION ---")
    sample_volume = read_float(
        "Sample volume (mL): ", minimum=0, allow_zero=False
    )
    edta_volume = read_float(
        "EDTA volume used (mL): ", minimum=0, allow_zero=False
    )
    molarity = read_float(
        "EDTA molarity (mol/L): ", minimum=0, allow_zero=False
    )
    show_hardness_report(sample_volume, edta_volume, molarity)


def full_analysis():
    """Calculate total, temporary and permanent hardness."""
    print("\n--- FULL HARDNESS ANALYSIS (WITH ALKALINITY) ---")
    sample_volume = read_float(
        "Sample volume (mL): ", minimum=0, allow_zero=False
    )
    edta_volume = read_float(
        "EDTA volume used for total hardness (mL): ",
        minimum=0, allow_zero=False
    )
    molarity = read_float(
        "EDTA molarity (mol/L): ", minimum=0, allow_zero=False
    )
    alkalinity = read_float(
        "Total alkalinity as CaCO3 (mg/L): ",
        minimum=0, allow_zero=True
    )
    show_hardness_report(sample_volume, edta_volume, molarity, alkalinity)


def show_notes():
    """Display theory and assumptions used by this program."""
    print("\n" + "=" * 68)
    print("THEORY, FORMULA AND ASSUMPTIONS")
    print("=" * 68)
    print("""
EDTA (ethylenediaminetetraacetic acid) forms a stable 1:1 complex with
Ca2+ and Mg2+. The titre is therefore a measure of total calcium plus
magnesium.

Formula:
  Total hardness (ppm as CaCO3)
      = (V_EDTA x M_EDTA x 100.09 x 1000) / V_sample

  V_EDTA   = volume of EDTA used (mL)
  M_EDTA   = molarity of EDTA (mol/L)
  V_sample = volume of water sample (mL)
  100.09   = molar mass of CaCO3 (g/mol)

Temporary (carbonate) hardness is due to Ca/Mg bicarbonates. Permanent
(non-carbonate) hardness is due to Ca/Mg chlorides and sulfates. A
common relationship is:
  Temporary hardness = min(total hardness, total alkalinity as CaCO3)
  Permanent hardness = total hardness - temporary hardness

Assumptions and limitations:
  * The EDTA reacts only with Ca2+ and Mg2+ under the chosen conditions.
  * Alkalinity must be measured as CaCO3 equivalent; without it the
    temporary/permanent split cannot be determined.
  * The 75/150/300 mg/L classification is a commonly used scale; other
    agencies use slightly different cut-offs.
  * Sample volume, titre and molarity must be accurate; side reactions
    and indicator errors are not corrected by this program.
""")


def run():
    """Interactive menu for Assignment 1."""
    while True:
        print("\n" + "=" * 68)
        print("ASSIGNMENT 1: WATER ANALYSIS AND HARDNESS CALCULATION")
        print("=" * 68)
        print("1. Quick total hardness calculation")
        print("2. Full analysis (total, temporary and permanent hardness)")
        print("3. Theory, formula and assumptions")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            quick_analysis()
            pause()
        elif choice == "2":
            full_analysis()
            pause()
        elif choice == "3":
            show_notes()
            pause()
        elif choice == "4":
            print("\nExiting Assignment 1. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 1.")
```

## 8. Test Cases

Minimum three test cases are provided. Each test case was executed with the
program; the verification result is shown.

['### Test 1: TC1: Realistic quick total hardness\n\n**Input sequence:**\n\n```text\n1\n25\n20\n0.01\n\n4\n```\n\n**Expected output (key lines):**\n\n```text\nTotal hardness             : 800.72 ppm as CaCO3\nHardness classification    : Very hard```\n\n**Verification:** PASS\n', '### Test 2: TC2: Full analysis with alkalinity\n\n**Input sequence:**\n\n```text\n2\n25\n20\n0.01\n100\n\n4\n```\n\n**Expected output (key lines):**\n\n```text\nTemporary (carbonate)    : 100.00 ppm\nPermanent (non-carbonate): 700.72 ppm\n87.51% of total```\n\n**Verification:** PASS\n', '### Test 3: TC3: Invalid sample-volume recovery\n\n**Input sequence:**\n\n```text\n1\nabc\n25\n20\n0.01\n\n4\n```\n\n**Expected output (key lines):**\n\n```text\n[Error] Please enter a valid number\nTotal hardness             : 800.72 ppm as CaCO3```\n\n**Verification:** PASS\n']

## 9. Sample Output

The following is an actual run using the sample input for this assignment.

```text

====================================================================
ASSIGNMENT 1: WATER ANALYSIS AND HARDNESS CALCULATION
====================================================================
1. Quick total hardness calculation
2. Full analysis (total, temporary and permanent hardness)
3. Theory, formula and assumptions
4. Exit
Enter your choice (1-4): 
--- QUICK TOTAL HARDNESS CALCULATION ---
Sample volume (mL): EDTA volume used (mL): EDTA molarity (mol/L): 
====================================================================
WATER HARDNESS REPORT
====================================================================
Sample volume              : 25.00 mL
EDTA volume used           : 20.00 mL
EDTA molarity              : 0.0100 mol/L
Total hardness             : 800.72 ppm as CaCO3
Hardness classification    : Very hard

Temporary/permanent split: not calculated.
Reason: total alkalinity was not supplied. A separate
alkalinity measurement is required to split the hardness.

Press Enter to return to the menu...
====================================================================
ASSIGNMENT 1: WATER ANALYSIS AND HARDNESS CALCULATION
====================================================================
1. Quick total hardness calculation
2. Full analysis (total, temporary and permanent hardness)
3. Theory, formula and assumptions
4. Exit
Enter your choice (1-4): 
Exiting Assignment 1. Thank you.

```

## 10. Result and Conclusion

The program correctly applies the EDTA stoichiometry and the CaCO3 equivalent
calculation. The realistic case gives 800.72 ppm, classified as very hard. The
full-analysis case shows that 100.00 ppm is temporary and 700.72 ppm is permanent
when alkalinity is 100 mg/L as CaCO3. Invalid input is rejected and the calculation
continues. The tool is useful for preliminary water-hardness assessment, but it
must be supported by proper sampling, standardization and safety practices.

## 11. Engineering Applications

Water-treatment plant design, boiler feedwater assessment, cooling-tower makeup
water, swimming-pool and irrigation water testing, municipal water quality reports,
and laboratory QC of EDTA titrants.

---

## Notes and Assumptions

The EDTA reacts selectively with Ca2+ and Mg2+ under the chosen conditions.
Temporary hardness is represented by the supplied alkalinity; without alkalinity,
the split cannot be determined uniquely. The 75/150/300 mg/L classification is a
commonly used scale, and other agencies may use different cut-offs. The program
does not correct for indicator error, side reactions or volumetric uncertainty.

## Files

- `assignment1.py`: runnable Python program.
- `main.py`: menu-driven launcher for all assignments.
- This document: problem statement, theory, formulas, algorithm, flowchart,
  source code, test cases, sample output, result and applications.
