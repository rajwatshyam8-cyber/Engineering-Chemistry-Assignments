"""
Assignment 6: Wavelength to Frequency Conversion
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

SPEED_OF_LIGHT = 3.00e8  # m/s, as specified in the assignment


def read_float(prompt, minimum=None, allow_zero=True):
    """Read a floating-point value and keep asking until it is valid."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  [Error] Please enter a valid number (for example, 2.5).")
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


def calculate(wavelength_um):
    """Convert wavelength in micrometres to frequency and wavenumber."""
    wavelength_m = wavelength_um * 1e-6
    wavelength_cm = wavelength_um * 1e-4

    frequency_hz = SPEED_OF_LIGHT / wavelength_m
    wavenumber_cm = 1.0 / wavelength_cm
    wavenumber_m = 1.0 / wavelength_m

    return {
        "wavelength_m": wavelength_m,
        "wavelength_cm": wavelength_cm,
        "frequency_hz": frequency_hz,
        "wavenumber_cm": wavenumber_cm,
        "wavenumber_m": wavenumber_m,
    }


def show_results(wavelength_um):
    """Display the conversion and a consistency check."""
    result = calculate(wavelength_um)
    frequency = result["frequency_hz"]
    wavelength_m = result["wavelength_m"]

    print("\n" + "=" * 74)
    print("WAVELENGTH TO FREQUENCY AND WAVENUMBER CONVERSION")
    print("=" * 74)
    print(f"Wavelength input                  : {wavelength_um:.6g} um")
    print(f"Wavelength in metres              : {wavelength_m:.6e} m")
    print(f"Wavelength in centimetres         : {result['wavelength_cm']:.6e} cm")
    print(f"Frequency (c / lambda)            : {frequency:.6e} Hz")
    print(f"Frequency in terahertz            : {frequency / 1e12:.6f} THz")
    print(f"Wavenumber (1 / lambda)           : {result['wavenumber_cm']:.4f} cm^-1")
    print(f"Wavenumber in metres^-1           : {result['wavenumber_m']:.6e} m^-1")

    check = frequency * wavelength_m
    print("\nConsistency check (f x lambda):")
    print(f"  {frequency:.6e} Hz x {wavelength_m:.6e} m = "
          f"{check:.6e} m/s")
    print(f"  Specified speed of light       = {SPEED_OF_LIGHT:.6e} m/s")

    if 2.5 <= wavelength_um <= 25.0:
        print("\nNote: this wavelength is within the common mid-IR range")
        print("(approximately 2.5-25 um, or 4000-400 cm^-1).")
    else:
        print("\nNote: this wavelength is outside the common mid-IR range.")
        print("The conversion is still mathematically valid; interpret the")
        print("result according to the spectral region you are studying.")


def single_conversion():
    """Convert one wavelength value."""
    print("\n--- WAVELENGTH CONVERSION ---")
    wavelength = read_float(
        "Wavelength (micrometres, um): ",
        minimum=0, allow_zero=False
    )
    show_results(wavelength)
    pause()


def show_formula():
    """Display the formulas, units and assumptions."""
    print("\n" + "=" * 74)
    print("WAVELENGTH, FREQUENCY AND WAVENUMBER: FORMULAS AND NOTES")
    print("=" * 74)
    print("""
Formulas:

    Frequency (Hz) = c / lambda
    Wavenumber (cm^-1) = 1 / lambda

with lambda expressed in the same length unit used for the wavenumber.
For wavelength in micrometres:

    lambda (m) = wavelength (um) x 10^-6
    lambda (cm) = wavelength (um) x 10^-4

    frequency (Hz) = (3.00 x 10^8 m/s) / lambda (m)
    wavenumber (cm^-1) = 1 / lambda (cm)

The assignment specifies c = 3 x 10^8 m/s. This program uses that value.
Using the more exact speed of light (2.99792458 x 10^8 m/s) would change
the last digits of the result.
""")


def run():
    """Interactive menu for Assignment 6."""
    while True:
        print("\n" + "=" * 74)
        print("ASSIGNMENT 6: WAVELENGTH TO FREQUENCY CONVERSION")
        print("=" * 74)
        print("1. Convert wavelength to frequency and wavenumber")
        print("2. Show formula, units and assumptions")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            single_conversion()
        elif choice == "2":
            show_formula()
            pause()
        elif choice == "3":
            print("\nExiting Assignment 6. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 6.")