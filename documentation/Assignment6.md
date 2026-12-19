# Assignment 6: Wavelength to Frequency Conversion


Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
Subject: Engineering Chemistry
Course: B.Tech CSE, Semester 1


## 1. Problem Statement

To write a Python program that converts a wavelength given in micrometres into
frequency in hertz and wavenumber in cm^-1 for use in IR spectroscopy, with
properly formatted results and input validation.

## 2. Objective

To apply the wave relationship c = f lambda and the wavenumber definition
nu = 1/lambda, and to practise unit conversion between micrometres, metres and
centimetres.

## 3. Chemistry Theory

In IR spectroscopy, infrared radiation is characterized by wavelength, frequency
and wavenumber. The frequency f and wavelength lambda are related by the speed
of light c:

    c = f lambda

Wavenumber is the reciprocal of wavelength and is commonly expressed in cm^-1.
It is useful in IR spectroscopy because functional-group absorption bands are
often reported as wavenumbers. For a wavelength in micrometres:

    lambda (m) = wavelength (um) x 10^-6
    lambda (cm) = wavelength (um) x 10^-4

The assignment specifies c = 3 x 10^8 m/s. The program uses this value.

## 4. Formula Used

Frequency:

    f (Hz) = c / lambda (m)

with c = 3.00 x 10^8 m/s.

Wavenumber:

    nu (cm^-1) = 1 / lambda (cm)

Unit conversions:

    lambda (m) = wavelength (um) x 10^-6
    lambda (cm) = wavelength (um) x 10^-4

For example, 2.5 um = 2.5 x 10^-6 m = 2.5 x 10^-4 cm.

## 5. Algorithm

1. Start the program and display the Assignment 6 menu.
2. Choose conversion or formula/notes display, or exit.
3. For conversion, read and validate the wavelength in micrometres.
4. Require the wavelength to be greater than zero.
5. Convert micrometres to metres and centimetres.
6. Calculate frequency as c / lambda_m.
7. Calculate wavenumber as 1 / lambda_cm.
8. Display the input, converted lengths, frequency, wavenumber and a
   consistency check f x lambda = c.
9. Warn if the wavelength is outside the common mid-IR range, while still
   showing the mathematical result.
10. Return to the menu or exit.

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display main menu/]
    B --> C{Choice?}
    C -->|1| D[/Read wavelength in micrometres/]
    D --> E{Wavelength greater than zero?}
    E -->|No| F[/Display validation error/]
    F --> B
    E -->|Yes| G[/Convert micrometres to metres and centimetres/]
    G --> H[/Calculate frequency and wavenumber/]
    H --> I[/Display formatted results and consistency check/]
    I --> J([Return to menu])
    C -->|2| K[/Display formulas, units and assumptions/]
    K --> J
    C -->|3| L([End])
    J --> B
```

## 7. Complete Python Code

The complete source is also available in the project file `assignment6.py`.

```python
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
```

## 8. Test Cases

The following cases were executed with the program. Verification results are shown.

['### Test 1: TC1: 2.5 micrometres\n\n**Input sequence:**\n\n```text\n1\n2.5\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\nFrequency (c / lambda)            : 1.200000e+14 Hz\nWavenumber (1 / lambda)           : 4000.0000 cm^-1```\n\n**Verification:** PASS\n', '### Test 2: TC2: 10 micrometres\n\n**Input sequence:**\n\n```text\n1\n10\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\nFrequency (c / lambda)            : 3.000000e+13 Hz\nWavenumber (1 / lambda)           : 1000.0000 cm^-1```\n\n**Verification:** PASS\n', '### Test 3: TC3: Invalid zero then valid 5 micrometres\n\n**Input sequence:**\n\n```text\n1\n0\n5\n\n3\n```\n\n**Expected output (key lines):**\n\n```text\n[Error] The value must be greater than 0.\nFrequency (c / lambda)            : 6.000000e+13 Hz\nWavenumber (1 / lambda)           : 2000.0000 cm^-1```\n\n**Verification:** PASS\n']

## 9. Sample Execution Output

The following is an actual run using the sample input for this assignment.

```text

==========================================================================
ASSIGNMENT 6: WAVELENGTH TO FREQUENCY CONVERSION
==========================================================================
1. Convert wavelength to frequency and wavenumber
2. Show formula, units and assumptions
3. Exit
Enter your choice (1-3): 
--- WAVELENGTH CONVERSION ---
Wavelength (micrometres, um): 
==========================================================================
WAVELENGTH TO FREQUENCY AND WAVENUMBER CONVERSION
==========================================================================
Wavelength input                  : 2.5 um
Wavelength in metres              : 2.500000e-06 m
Wavelength in centimetres         : 2.500000e-04 cm
Frequency (c / lambda)            : 1.200000e+14 Hz
Frequency in terahertz            : 120.000000 THz
Wavenumber (1 / lambda)           : 4000.0000 cm^-1
Wavenumber in metres^-1           : 4.000000e+05 m^-1

Consistency check (f x lambda):
  1.200000e+14 Hz x 2.500000e-06 m = 3.000000e+08 m/s
  Specified speed of light       = 3.000000e+08 m/s

Note: this wavelength is within the common mid-IR range
(approximately 2.5-25 um, or 4000-400 cm^-1).

Press Enter to return to the menu...
==========================================================================
ASSIGNMENT 6: WAVELENGTH TO FREQUENCY CONVERSION
==========================================================================
1. Convert wavelength to frequency and wavenumber
2. Show formula, units and assumptions
3. Exit
Enter your choice (1-3): 
Exiting Assignment 6. Thank you.

```

## 10. Result and Conclusion

The program correctly converts 2.5 um to 1.200000e+14 Hz and 4000.0000 cm^-1,
and 10 um to 3.000000e+13 Hz and 1000.0000 cm^-1. A zero wavelength is rejected
and 5 um is accepted, giving 6.000000e+13 Hz and 2000.0000 cm^-1. The
consistency check confirms f x lambda = 3.000000e+08 m/s. Input validation and
unit conversions work as intended.

## 11. Engineering Applications

IR spectroscopy, Fourier-transform IR (FTIR) interpretation, spectrophotometry,
chemometrics, molecular vibration studies, and teaching the relationship
between wavelength, frequency and wavenumber.

---

## Assumptions and Limitations

The speed of light is taken as 3.00 x 10^8 m/s, as specified in the assignment.
The more exact value 2.99792458 x 10^8 m/s would change the last digits. The
calculation is purely mathematical and does not measure a spectrum. The common
mid-IR range is approximately 2.5-25 um (4000-400 cm^-1); values outside this
range are still converted but may belong to another spectral region.
