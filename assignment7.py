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