# Assignment 8: IR Functional Group Identification


Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
Subject: Engineering Chemistry
Course: B.Tech CSE, Semester 1


## 1. Problem Statement

To create a simple menu-driven Python program that identifies probable IR
functional groups from an absorption peak value, using dictionaries or arrays for
multiple ranges, handling unmatched peaks, and including the sample data:
1700 cm^-1 = C=O, 3200-3600 cm^-1 = O-H, and 2850-3000 cm^-1 = C-H.

## 2. Objective

To implement range-based lookup with a list of dictionaries, practise menu-driven
program design, and understand that IR functional-group identification is
probable rather than absolute.

## 3. Chemistry Theory

Infrared absorption occurs when molecular vibrations match the energy of IR
radiation. Different functional groups absorb at characteristic wavenumbers.
The sample data given are:

    1700 cm^-1 = C=O
    3200-3600 cm^-1 = O-H
    2850-3000 cm^-1 = C-H

The program uses a list of dictionaries, each containing a group name, a range,
a sample value and a note. The C=O entry uses the common 1650-1750 cm^-1 carbonyl
range so that nearby carbonyl peaks are not falsely reported as unmatched;
1700 cm^-1 lies within this range. O-H and C-H use the ranges supplied in the
assignment. A peak outside all ranges is reported as unmatched, with the nearest
range shown only as guidance.

## 4. Formula Used

No numerical formula is required. The program uses range matching:

    if low <= peak <= high for any reference range:
        display that functional group
    else:
        display "unmatched" and the nearest reference range

The nearest-range distance is:

    distance = low - peak if peak < low
    distance = peak - high if peak > high
    distance = 0 if peak is inside the range

This distance is for guidance only and is not a confirmation.

## 5. Algorithm

1. Start the program and display the Assignment 8 menu.
2. Choose identification, reference-table display, or exit.
3. For identification, read and validate the IR peak in cm^-1.
4. Require the peak to be greater than zero.
5. Search the list of reference ranges for a match.
6. If a range matches, display the probable group, range, sample value and note.
7. If no range matches, display an unmatched message and the nearest range with
   its distance, clearly stating that it is not a confirmed match.
8. Optionally display the full reference table.
9. Return to the menu or exit.

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display main menu/]
    B --> C{Choice?}
    C -->|1| D[/Read IR peak in cm^-1/]
    D --> E{Peak greater than zero?}
    E -->|No| F[/Display validation error/]
    F --> B
    E -->|Yes| G{Fall within any reference range?}
    G -->|Yes| H[/Display probable functional group/]
    G -->|No| I[/Display unmatched message and nearest range/]
    H --> J([Return to menu])
    I --> J
    C -->|2| K[/Display reference ranges and notes/]
    K --> J
    C -->|3| L([End])
    J --> B
```

## 7. Complete Python Code

The complete source is also available in the project file `assignment8.py`.

```python
"""
Assignment 8: IR Functional Group Identification
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

# IR reference ranges in cm^-1. The C=O entry uses the common carbonyl range
# and includes the sample value 1700 cm^-1.
FUNCTION_GROUPS = [
    {
        "name": "C=O",
        "range": (1650, 1750),
        "sample": "1700 cm^-1",
        "note": "Carbonyl stretch (aldehydes, ketones, esters, amides, acids).",
    },
    {
        "name": "O-H",
        "range": (3200, 3600),
        "sample": "3400 cm^-1",
        "note": "O-H stretch (alcohols, phenols, carboxylic acids; broad band).",
    },
    {
        "name": "C-H",
        "range": (2850, 3000),
        "sample": "2900 cm^-1",
        "note": "C-H stretch (sp3 C-H; alkanes and many alkyl groups).",
    },
]


def read_float(prompt, minimum=None, allow_zero=True):
    """Read a floating-point value and keep asking until it is valid."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  [Error] Please enter a valid number (for example, 1700).")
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


def identify_group(peak):
    """Return the matching reference group, or None if there is no match."""
    for group in FUNCTION_GROUPS:
        low, high = group["range"]
        if low <= peak <= high:
            return group
    return None


def distance_to_range(peak, group):
    """Return the distance from a peak to a reference range."""
    low, high = group["range"]
    if peak < low:
        return low - peak
    if peak > high:
        return peak - high
    return 0.0


def nearest_group(peak):
    """Return the reference range closest to the peak, for guidance only."""
    return min(FUNCTION_GROUPS, key=lambda group: distance_to_range(peak, group))


def show_reference_table():
    """Display all reference ranges and notes."""
    print("\n" + "=" * 90)
    print("IR FUNCTIONAL GROUP REFERENCE RANGES (cm^-1)")
    print("=" * 90)
    print(f"{'Group':<10}{'Range':<22}{'Sample value':<18}Note")
    print("-" * 90)
    for group in FUNCTION_GROUPS:
        low, high = group["range"]
        print(f"{group['name']:<10}{f'{low}-{high}':<22}"
              f"{group['sample']:<18}{group['note']}")


def identify_peak():
    """Identify one IR peak and handle unmatched values."""
    print("\n--- IR FUNCTIONAL GROUP IDENTIFICATION ---")
    peak = read_float(
        "IR peak value (cm^-1): ",
        minimum=0, allow_zero=False
    )

    group = identify_group(peak)
    print("\n" + "=" * 74)
    print(f"IR PEAK ANALYSIS: {peak:.4f} cm^-1")
    print("=" * 74)

    if group is not None:
        low, high = group["range"]
        print(f"Probable functional group : {group['name']}")
        print(f"Reference range           : {low}-{high} cm^-1")
        print(f"Sample value              : {group['sample']}")
        print(f"Note                      : {group['note']}")
        print("\nThis is a probable identification based on the reference ranges.")
        print("IR bands can overlap; confirm with other spectroscopic data.")
    else:
        print("No functional group matched the entered peak in this reference table.")
        nearest = nearest_group(peak)
        low, high = nearest["range"]
        print(f"Nearest reference range   : {nearest['name']} "
              f"({low}-{high} cm^-1), distance "
              f"{distance_to_range(peak, nearest):.2f} cm^-1")
        print("This nearest range is for guidance only and is NOT a confirmed match.")
        print("Check the peak value, instrument resolution, sample thickness and")
        print("possible overlapping bands before drawing a conclusion.")


def single_identification():
    """Run one peak identification."""
    identify_peak()
    pause()


def run():
    """Interactive menu for Assignment 8."""
    while True:
        print("\n" + "=" * 90)
        print("ASSIGNMENT 8: IR FUNCTIONAL GROUP IDENTIFICATION")
        print("=" * 90)
        print("1. Identify functional group from an IR peak")
        print("2. Show reference ranges and notes")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            single_identification()
        elif choice == "2":
            show_reference_table()
            pause()
        elif choice == "3":
            print("\nExiting Assignment 8. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 8.")
```

## 8. Test Cases

The following cases were executed with the program. Verification results are shown.

['### Test 1: TC1: 1700 cm^-1 gives C=O\n\n**Input sequence:**\n\n```text\n1\n1700\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\nProbable functional group : C=O\nReference range           : 1650-1750 cm^-1```\n\n**Verification:** PASS\n', '### Test 2: TC2: 3400 cm^-1 gives O-H\n\n**Input sequence:**\n\n```text\n1\n3400\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\nProbable functional group : O-H\nReference range           : 3200-3600 cm^-1```\n\n**Verification:** PASS\n', '### Test 3: TC3: 2900 cm^-1 gives C-H\n\n**Input sequence:**\n\n```text\n1\n2900\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\nProbable functional group : C-H\nReference range           : 2850-3000 cm^-1```\n\n**Verification:** PASS\n', '### Test 4: TC4: 2000 cm^-1 is unmatched\n\n**Input sequence:**\n\n```text\n1\n2000\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\nNo functional group matched\nNearest reference range   : C=O (1650-1750 cm^-1), distance 250.00 cm^-1```\n\n**Verification:** PASS\n']

## 9. Sample Execution Output

The following is an actual run using the sample input for this assignment.

```text

==========================================================================================
ASSIGNMENT 8: IR FUNCTIONAL GROUP IDENTIFICATION
==========================================================================================
1. Identify functional group from an IR peak
2. Show reference ranges and notes
3. Exit
Enter your choice (1-3): 
--- IR FUNCTIONAL GROUP IDENTIFICATION ---
IR peak value (cm^-1): 
==========================================================================
IR PEAK ANALYSIS: 1700.0000 cm^-1
==========================================================================
Probable functional group : C=O
Reference range           : 1650-1750 cm^-1
Sample value              : 1700 cm^-1
Note                      : Carbonyl stretch (aldehydes, ketones, esters, amides, acids).

This is a probable identification based on the reference ranges.
IR bands can overlap; confirm with other spectroscopic data.

Press Enter to return to the menu...
==========================================================================================
ASSIGNMENT 8: IR FUNCTIONAL GROUP IDENTIFICATION
==========================================================================================
1. Identify functional group from an IR peak
2. Show reference ranges and notes
3. Exit
Enter your choice (1-3): 
Exiting Assignment 8. Thank you.

```

## 10. Result and Conclusion

The program identifies 1700 cm^-1 as C=O, 3400 cm^-1 as O-H, and 2900 cm^-1 as
C-H using the reference ranges. A peak at 2000 cm^-1 is reported as unmatched,
with C=O shown as the nearest range at a distance of 250.00 cm^-1 and an explicit
warning that this is not a confirmed match. The menu, dictionary/list lookup,
input validation and unmatched handling all work as intended.

## 11. Engineering Applications

IR spectroscopy teaching and laboratory exercises, preliminary functional-group
screening, chemistry demonstrations, and as a starting point for interpretation
with other spectroscopic techniques.

---

## Assumptions and Limitations

The reference ranges are simplified teaching ranges. Real IR spectra can show
overlapping bands, broad O-H absorption, multiple C-H environments, and
sample- or instrument-dependent shifts. The C=O range is widened to 1650-1750
cm^-1 to include the sample value 1700 cm^-1 and common carbonyl compounds.
A match is a probable identification, not a definitive structural proof; confirm
with other spectroscopic or chemical evidence.
