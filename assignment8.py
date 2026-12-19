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