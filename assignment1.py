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