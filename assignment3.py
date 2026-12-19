"""
Assignment 3: Lubricants and Their Properties
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

import math

# ASTM D2270 / ISO 2909 Table X2.1 coefficients for L and H.
# Each row is (lower_Y, upper_Y, a_L, b_L, c_L, a_H, b_H, c_H).
# L = 0.8353Y^2 + 14.67Y - 216 for Y > 70; the table covers 2-70 mm2/s.
LH_TABLE = [
    (2.0, 3.8, 1.14673, 1.7576, -0.109, 0.84155, 1.5521, -0.077),
    (3.8, 4.4, 3.38095, -15.4952, 33.196, 0.78571, 1.7929, -0.183),
    (4.4, 5.0, 2.5000, -7.2143, 13.812, 0.82143, 1.5679, 0.119),
    (5.0, 6.4, 0.10100, 16.6350, -45.469, 0.04985, 9.1613, -18.557),
    (6.4, 7.0, 3.35714, -23.5643, 78.466, 0.22619, 7.7369, -16.656),
    (7.0, 7.7, 0.01191, 21.4750, -72.870, 0.79762, -0.7321, 14.610),
    (7.7, 9.0, 0.41858, 16.1558, -56.040, 0.05794, 10.5156, -28.240),
    (9.0, 12.0, 0.88779, 7.5527, -16.600, 0.26665, 6.7015, -10.810),
    (12.0, 15.0, 0.76720, 10.7972, -38.180, 0.20073, 8.4658, -22.490),
    (15.0, 18.0, 0.97305, 5.3135, -2.200, 0.28889, 5.9741, -4.930),
    (18.0, 22.0, 0.97256, 5.2500, -0.980, 0.24504, 7.4160, -16.730),
    (22.0, 28.0, 0.91413, 7.4759, -21.820, 0.20323, 9.1267, -34.230),
    (28.0, 40.0, 0.87031, 9.7157, -50.770, 0.18411, 10.1015, -46.750),
    (40.0, 55.0, 0.84703, 12.6752, -133.310, 0.17029, 11.4866, -80.620),
    (55.0, 70.0, 0.85921, 11.1009, -83.19, 0.17130, 11.3680, -76.940),
]


def read_float(prompt, minimum=None, allow_zero=True):
    """Read a floating-point value and keep asking until it is valid."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  [Error] Please enter a valid number (for example, 46).")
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


def read_text(prompt):
    """Read a non-empty line of text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  [Error] Please enter a name.")


def pause():
    """Wait for the user before returning to the menu."""
    input("\nPress Enter to return to the menu...")


def lh_for_y(y):
    """Return L and H from the ASTM D2270 table for Y at 100 C."""
    if y > 70.0:
        l_val = 0.83531 * y**2 + 14.6731 * y - 216.246
        h_val = 0.16841 * y**2 + 11.8493 * y - 96.947
        return l_val, h_val

    for lower, upper, a_l, b_l, c_l, a_h, b_h, c_h in LH_TABLE:
        if lower <= y < upper:
            l_val = a_l * y**2 + b_l * y + c_l
            h_val = a_h * y**2 + b_h * y + c_h
            return l_val, h_val

    raise ValueError("Y is outside the ASTM D2270 range (must be at least 2 mm2/s).")


def calculate_viscosity_index(u, y):
    """
    Calculate viscosity index using ASTM D2270.

    U = kinematic viscosity at 40 C; Y = kinematic viscosity at 100 C.
    Returns (VI, L, H, method).
    """
    if y < 2.0:
        raise ValueError("Viscosity index is not defined for Y < 2 mm2/s.")
    if u <= 0 or y <= 0:
        raise ValueError("Viscosities must be positive.")

    l_val, h_val = lh_for_y(y)

    if abs(u - h_val) < 1e-12:
        return 100.0, l_val, h_val, "U = H (VI = 100)"
    if u > h_val:
        vi = (l_val - u) / (l_val - h_val) * 100.0
        return vi, l_val, h_val, "linear interpolation (VI <= 100)"
    n = (math.log10(h_val) - math.log10(u)) / math.log10(y)
    vi = (10**n - 1.0) / 0.00715 + 100.0
    return vi, l_val, h_val, "logarithmic interpolation (VI > 100)"


def interpret_vi(vi):
    """Return a simple verbal interpretation of the viscosity index."""
    if vi < 0:
        return "Very poor temperature-thinning behaviour (unusual; check data)."
    if vi < 90:
        return "Low viscosity index; viscosity falls noticeably with temperature."
    if vi <= 120:
        return "Moderate viscosity index; typical of many mineral oils."
    if vi <= 150:
        return "High viscosity index; good viscosity-temperature behaviour."
    return "Very high viscosity index; excellent resistance to thinning."


def analyse_lubricant(name, u, y, flash_point, fire_point, cloud_point, pour_point):
    """Calculate and display all requested lubricant properties."""
    vi, l_val, h_val, method = calculate_viscosity_index(u, y)
    ratio = u / y
    fire_margin = fire_point - flash_point

    print("\n" + "=" * 74)
    print(f"LUBRICANT PROPERTIES: {name}")
    print("=" * 74)
    print(f"Kinematic viscosity at 40 C (U)      : {u:.2f} mm2/s (cSt)")
    print(f"Kinematic viscosity at 100 C (Y)     : {y:.2f} mm2/s (cSt)")
    print(f"Viscosity ratio (U/Y)                : {ratio:.4f}")
    print(f"Reference L (40 C, VI = 0)           : {l_val:.3f} mm2/s")
    print(f"Reference H (40 C, VI = 100)         : {h_val:.3f} mm2/s")
    print(f"Viscosity index (VI)                 : {vi:.2f} "
          f"(reported as {round(vi)})")
    print(f"VI method                            : {method}")
    print(f"VI interpretation                    : {interpret_vi(vi)}")
    print(f"Flash point                          : {flash_point:.2f} deg C")
    print(f"Fire point                           : {fire_point:.2f} deg C")
    print(f"Fire point - flash point             : {fire_margin:.2f} deg C")
    print(f"Cloud point                          : {cloud_point:.2f} deg C")
    print(f"Pour point                           : {pour_point:.2f} deg C")

    print("\nNotes:")
    print("  * Cloud point is the temperature at which wax crystals begin to")
    print("    form; pour point is the lowest temperature at which the oil")
    print("    still flows (approximately).")
    print("  * A fire-point margin of about 10-40 deg C above the flash point")
    print("    is common for lubricating oils; always follow the supplier's data.")
    print("  * VI is an empirical temperature-sensitivity index, not a direct")
    print("    measure of lubricity or oxidation stability.")


def single_analysis():
    """Analyse one lubricant."""
    print("\n--- SINGLE LUBRICANT ANALYSIS ---")
    name = read_text("Lubricant name: ")
    u = read_float("Viscosity at 40 C (mm2/s): ", minimum=0, allow_zero=False)
    y = read_float("Viscosity at 100 C (mm2/s): ", minimum=0, allow_zero=False)
    flash = read_float("Flash point (deg C): ", minimum=0, allow_zero=False)
    fire = read_float("Fire point (deg C): ", minimum=0, allow_zero=False)
    cloud = read_float("Cloud point (deg C): ", minimum=-100, allow_zero=True)
    pour = read_float("Pour point (deg C): ", minimum=-100, allow_zero=True)

    try:
        analyse_lubricant(name, u, y, flash, fire, cloud, pour)
    except ValueError as error:
        print(f"\n[Error] {error}")
    pause()


def compare_two():
    """Compare two lubricants side by side."""
    print("\n--- COMPARISON OF TWO LUBRICANTS ---")

    def read_lubricant(label):
        print(f"\n{label}")
        name = read_text(f"  Name: ")
        u = read_float("  Viscosity at 40 C (mm2/s): ", minimum=0, allow_zero=False)
        y = read_float("  Viscosity at 100 C (mm2/s): ", minimum=0, allow_zero=False)
        flash = read_float("  Flash point (deg C): ", minimum=0, allow_zero=False)
        fire = read_float("  Fire point (deg C): ", minimum=0, allow_zero=False)
        cloud = read_float("  Cloud point (deg C): ", minimum=-100, allow_zero=True)
        pour = read_float("  Pour point (deg C): ", minimum=-100, allow_zero=True)
        return {
            "name": name, "u": u, "y": y, "flash": flash, "fire": fire,
            "cloud": cloud, "pour": pour
        }

    a = read_lubricant("Lubricant A")
    b = read_lubricant("Lubricant B")

    try:
        vi_a, _, _, _ = calculate_viscosity_index(a["u"], a["y"])
        vi_b, _, _, _ = calculate_viscosity_index(b["u"], b["y"])
    except ValueError as error:
        print(f"\n[Error] {error}")
        pause()
        return

    rows = [
        ("Viscosity at 40 C (mm2/s)", f"{a['u']:.2f}", f"{b['u']:.2f}"),
        ("Viscosity at 100 C (mm2/s)", f"{a['y']:.2f}", f"{b['y']:.2f}"),
        ("Viscosity ratio (U/Y)", f"{a['u'] / a['y']:.4f}",
         f"{b['u'] / b['y']:.4f}"),
        ("Viscosity index", f"{vi_a:.2f}", f"{vi_b:.2f}"),
        ("Flash point (deg C)", f"{a['flash']:.2f}", f"{b['flash']:.2f}"),
        ("Fire point (deg C)", f"{a['fire']:.2f}", f"{b['fire']:.2f}"),
        ("Fire point - flash point (deg C)",
         f"{a['fire'] - a['flash']:.2f}", f"{b['fire'] - b['flash']:.2f}"),
        ("Cloud point (deg C)", f"{a['cloud']:.2f}", f"{b['cloud']:.2f}"),
        ("Pour point (deg C)", f"{a['pour']:.2f}", f"{b['pour']:.2f}"),
    ]

    print("\n" + "=" * 74)
    print("LUBRICANT COMPARISON")
    print("=" * 74)
    print(f"{'Property':<38}{a['name']:<20}{b['name']:<20}")
    print("-" * 74)
    for label, value_a, value_b in rows:
        print(f"{label:<38}{value_a:<20}{value_b:<20}")

    print("\nInterpretation:")
    if vi_a > vi_b:
        print(f"  {a['name']} has the higher viscosity index.")
    elif vi_b > vi_a:
        print(f"  {b['name']} has the higher viscosity index.")
    else:
        print("  The two lubricants have the same calculated viscosity index.")

    if a["flash"] > b["flash"]:
        print(f"  {a['name']} has the higher flash point.")
    elif b["flash"] > a["flash"]:
        print(f"  {b['name']} has the higher flash point.")
    else:
        print("  The two lubricants have the same flash point.")

    if a["u"] / a["y"] < b["u"] / b["y"]:
        print(f"  {a['name']} has the lower viscosity ratio (less thinning).")
    elif b["u"] / b["y"] < a["u"] / a["y"]:
        print(f"  {b['name']} has the lower viscosity ratio (less thinning).")
    else:
        print("  The two lubricants have the same viscosity ratio.")

    print("  Choose the lubricant based on the operating temperature, load,")
    print("  speed, material compatibility and supplier recommendations, not")
    print("  on viscosity index alone.")
    pause()


def show_method_notes():
    """Display the VI method, assumptions and limitations."""
    print("\n" + "=" * 74)
    print("VISCOSITY INDEX: METHOD, ASSUMPTIONS AND LIMITATIONS")
    print("=" * 74)
    print("""
The viscosity index (VI) describes how a lubricant's kinematic viscosity
changes with temperature. ASTM D2270 uses two reference oils:
  * L: 40 C viscosity of a reference oil with VI = 0, matched to the
    sample's 100 C viscosity Y.
  * H: 40 C viscosity of a reference oil with VI = 100, matched to Y.

If U (40 C viscosity) is greater than H:
    VI = (L - U) / (L - H) x 100
If U is less than H:
    N = (log10 H - log10 U) / log10 Y
    VI = (10^N - 1) / 0.00715 + 100
If U = H, VI = 100.

For Y between 2 and 70 mm2/s, L and H are obtained from the standard
table (with interpolation). For Y > 70 mm2/s, the standard polynomial
expressions are used. This program implements those equations.

Assumptions and limitations:
  * The oil is a Newtonian fluid at 40 C and 100 C; viscosity is taken
    independent of shear rate.
  * The sample is a petroleum or synthetic hydrocarbon oil. The empirical
    reference scale is not reliable for every ester, silicone or
    non-Newtonian fluid.
  * VI is defined only for Y >= 2 mm2/s. Values below this are not
    reported by the standard.
  * VI is an empirical scale based on two reference crude oils; it is not
    a fundamental thermodynamic property. Multigrade or polymer-thickened
    oils can behave differently from the reference oils.
  * The calculation uses only two viscosity readings; it does not measure
    oxidation stability, volatility, lubricity or compatibility.
  * Measured viscosities should be obtained by a standard method such as
    ASTM D445 or ISO 3104. Temperature control and instrument calibration
    affect the result.
  * The >100 VI logarithmic branch and the table interpolation introduce
    small approximations; the published standard uses table interpolation
    and specific rounding rules.
""")


def run():
    """Interactive menu for Assignment 3."""
    while True:
        print("\n" + "=" * 74)
        print("ASSIGNMENT 3: LUBRICANTS AND THEIR PROPERTIES")
        print("=" * 74)
        print("1. Analyse one lubricant")
        print("2. Compare two lubricants")
        print("3. Viscosity index method, assumptions and limitations")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            single_analysis()
        elif choice == "2":
            compare_two()
        elif choice == "3":
            show_method_notes()
            pause()
        elif choice == "4":
            print("\nExiting Assignment 3. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 3.")