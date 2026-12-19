"""
Assignment 2: Boiler Water Treatment and Softening
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

# Salt data: molar mass (g/mol) of the salt.
CALCIUM_SALTS = {
    "CACL2": {"name": "Calcium chloride, CaCl2", "molar_mass": 110.98},
    "CASO4": {"name": "Calcium sulfate, CaSO4", "molar_mass": 136.14},
}

MAGNESIUM_SALTS = {
    "MGSO4": {"name": "Magnesium sulfate, MgSO4", "molar_mass": 120.37},
    "MGC2": {"name": "Magnesium chloride, MgCl2", "molar_mass": 95.21},
}

CA_CO3_MOLAR_MASS = 100.09  # g/mol
CAOH2_MOLAR_MASS = 74.09    # g/mol
NA2CO3_MOLAR_MASS = 105.99  # g/mol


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


def read_choice(prompt, options):
    """Read a menu choice and keep asking until it is one of the options."""
    while True:
        choice = input(prompt).strip()
        if choice in options:
            return choice
        print(f"  [Error] Please enter one of: {', '.join(options)}")


def pause():
    """Wait for the user before returning to the menu."""
    input("\nPress Enter to return to the menu...")


def read_salt(salt_table, cation_name):
    """Ask for a salt formula and its mass, then return moles of cation."""
    print(f"\nSelect the {cation_name} salt:")
    keys = list(salt_table.keys())
    for key in keys:
        print(f"  {key:8s} - {salt_table[key]['name']}")

    key = read_choice("Enter salt key: ", keys)
    salt = salt_table[key]
    mass = read_float(
        f"Mass of {salt['name']} (g): ",
        minimum=0, allow_zero=True
    )
    moles = mass / salt["molar_mass"]
    return key, salt, mass, moles


def calculate_treatment(volume_l, ca_moles, mg_moles, bicarbonate_mg_l):
    """
    Calculate lime and soda requirements for a lime-soda analysis.

    Inputs are moles of Ca2+ and Mg2+ and bicarbonate concentration as
    CaCO3 (mg/L). Outputs are masses in grams.
    """
    # Temporary hardness expressed as CaCO3 mass and moles.
    temporary_mass_mg = bicarbonate_mg_l * volume_l
    temporary_mass_g = temporary_mass_mg / 1000.0
    temporary_mol_caco3 = temporary_mass_g / CA_CO3_MOLAR_MASS

    # Permanent hardness expressed as CaCO3 mass.
    ca_caco3_mass_g = ca_moles * CA_CO3_MOLAR_MASS
    mg_caco3_mass_g = mg_moles * CA_CO3_MOLAR_MASS
    permanent_mass_g = ca_caco3_mass_g + mg_caco3_mass_g

    # Lime: neutralises bicarbonate and precipitates Mg2+.
    lime_for_temporary_g = temporary_mol_caco3 * CAOH2_MOLAR_MASS
    lime_for_mg_g = mg_moles * CAOH2_MOLAR_MASS
    total_lime_g = lime_for_temporary_g + lime_for_mg_g

    # Soda: precipitates Ca2+ as CaCO3.
    soda_for_ca_g = ca_moles * NA2CO3_MOLAR_MASS

    return {
        "temporary_mass_g": temporary_mass_g,
        "ca_caco3_mass_g": ca_caco3_mass_g,
        "mg_caco3_mass_g": mg_caco3_mass_g,
        "permanent_mass_g": permanent_mass_g,
        "total_hardness_g": temporary_mass_g + permanent_mass_g,
        "lime_for_temporary_g": lime_for_temporary_g,
        "lime_for_mg_g": lime_for_mg_g,
        "total_lime_g": total_lime_g,
        "soda_for_ca_g": soda_for_ca_g,
    }


def display_results(volume_l, ca_salt_key, ca_salt, ca_mass, ca_moles,
                   mg_salt_key, mg_salt, mg_mass, mg_moles,
                   bicarbonate_mg_l):
    """Print the full lime-soda calculation."""
    result = calculate_treatment(
        volume_l, ca_moles, mg_moles, bicarbonate_mg_l
    )

    print("\n" + "=" * 74)
    print("BOILER WATER TREATMENT: LIME-SODA CALCULATION")
    print("=" * 74)
    print(f"Water volume                       : {volume_l:.2f} L")
    print(f"Calcium salt                       : {ca_salt['name']} ({ca_salt_key})")
    print(f"Calcium salt mass                  : {ca_mass:.3f} g")
    print(f"Moles of Ca2+                      : {ca_moles:.6f} mol")
    print(f"Calcium as CaCO3                   : {result['ca_caco3_mass_g']:.3f} g")
    print(f"Magnesium salt                     : {mg_salt['name']} ({mg_salt_key})")
    print(f"Magnesium salt mass                : {mg_mass:.3f} g")
    print(f"Moles of Mg2+                      : {mg_moles:.6f} mol")
    print(f"Magnesium as CaCO3                 : {result['mg_caco3_mass_g']:.3f} g")
    print(f"Bicarbonate (as CaCO3)             : {bicarbonate_mg_l:.2f} mg/L")
    print(f"Temporary hardness                 : {result['temporary_mass_g']:.3f} g "
          f"as CaCO3")
    print(f"Permanent hardness                 : {result['permanent_mass_g']:.3f} g "
          f"as CaCO3")
    print(f"Total hardness                     : {result['total_hardness_g']:.3f} g "
          f"as CaCO3")

    print("\nChemical requirements:")
    print(f"  Lime for temporary hardness      : "
          f"{result['lime_for_temporary_g']:.3f} g Ca(OH)2")
    print(f"  Lime for magnesium removal       : "
          f"{result['lime_for_mg_g']:.3f} g Ca(OH)2")
    print(f"  Total lime requirement           : "
          f"{result['total_lime_g']:.3f} g Ca(OH)2 "
          f"({result['total_lime_g'] / 1000:.4f} kg)")
    print(f"  Soda requirement for calcium     : "
          f"{result['soda_for_ca_g']:.3f} g Na2CO3 "
          f"({result['soda_for_ca_g'] / 1000:.4f} kg)")

    print("\nStoichiometry used:")
    print("  Ca2+ + CO3^2- -> CaCO3(s)          (1 mol Na2CO3 per mol Ca2+)")
    print("  Mg2+ + Ca(OH)2 -> Mg(OH)2(s) + Ca2+ (1 mol Ca(OH)2 per mol Mg2+)")
    print("  2HCO3^- + Ca(OH)2 -> CO3^2- + 2H2O + Ca2+ "
          "(1 mol Ca(OH)2 per mol CaCO3-equivalent bicarbonate)")

    print("\nAssumptions and limitations:")
    print("  * The calcium and magnesium salts are chloride or sulfate salts;")
    print("    they contribute permanent hardness.")
    print("  * Temporary hardness is represented only by the supplied bicarbonate.")
    print("  * Lime is assumed to be sufficient to precipitate all magnesium.")
    print("  * Soda is assumed to be required only for calcium; any excess")
    print("    magnesium would need additional soda after lime deficiency.")
    print("  * Reactions are assumed to go to completion with no side reactions,")
    print("    coprecipitation or carryover losses.")


def calculate_and_show():
    """Ask for the data and display the lime-soda result."""
    print("\n--- LIME-SODA REQUIREMENT CALCULATION ---")
    volume = read_float("Water volume (L): ", minimum=0, allow_zero=False)

    print("\nCalcium salt selection:")
    ca_key, ca_salt, ca_mass, ca_moles = read_salt(CALCIUM_SALTS, "calcium")

    print("\nMagnesium salt selection:")
    mg_key, mg_salt, mg_mass, mg_moles = read_salt(MAGNESIUM_SALTS, "magnesium")

    bicarbonate = read_float(
        "Bicarbonate concentration as CaCO3 (mg/L): ",
        minimum=0, allow_zero=True
    )

    display_results(
        volume, ca_key, ca_salt, ca_mass, ca_moles,
        mg_key, mg_salt, mg_mass, mg_moles, bicarbonate
    )
    pause()


def show_comparison():
    """Display a comparison of the three softening processes."""
    print("\n" + "=" * 74)
    print("COMPARISON OF SOFTENING PROCESSES")
    print("=" * 74)
    print(f"{'Process':<18}{'Principle / chemicals':<44}{'Best suited for':<24}")
    print("-" * 74)
    print(f"{'Lime-Soda':<18}{'Ca(OH)2 + Na2CO3; precipitates':<44}{'Hard boiler feed':<24}")
    print(f"{'':<18}{'Ca/Mg as carbonates/hydroxides':<44}{'with high hardness':<24}")
    print(f"{'Zeolite':<18}{'Na+-zeolite exchanges Na+ for':<44}{'Domestic/industrial':<24}")
    print(f"{'':<18}{'Ca2+/Mg2+; regenerated with NaCl':<44}{'softening':<24}")
    print(f"{'Ion Exchange':<18}{'Resin exchanges H+/OH- or':<44}{'High-purity water':<24}")
    print(f"{'':<18}{'Na+ for Ca2+/Mg2+; regenerated':<44}{'and polishing':<24}")

    print("\nDetailed comparison:")
    print("-" * 74)
    print("LIME-SODA PROCESS")
    print("  Principle: Lime removes bicarbonate and magnesium; soda removes")
    print("  calcium as insoluble calcium carbonate. The process is chemical")
    print("  precipitation and is suitable for large flows with high hardness.")
    print("  Advantages: low chemical cost per mole of hardness removed;")
    print("  well established for boiler feedwater; sludge can be settled.")
    print("  Limitations: sludge handling and disposal; lime/soda storage;")
    print("  not ideal for very small flows; pH and sludge control needed.")

    print("\nZEOLITE PROCESS")
    print("  Principle: Sodium-form zeolite exchanges Na+ for Ca2+ and Mg2+.")
    print("  The zeolite is regenerated with a concentrated NaCl brine.")
    print("  Advantages: automatic softening; compact unit; good for")
    print("  moderate hardness and repeated use; no precipitation sludge.")
    print("  Limitations: regenerant salt consumption; zeolite fouling by")
    print("  iron/organics; not suitable for very high hardness without pretreatment.")

    print("\nION-EXCHANGE PROCESS")
    print("  Principle: A cation resin exchanges H+ (or Na+) for Ca2+/Mg2+;")
    print("  an anion resin can remove accompanying anions. Regeneration uses")
    print("  acid/base or salt, depending on the resin.")
    print("  Advantages: very low residual hardness; high-purity water;")
    print("  compact and flexible; good for polishing and demineralization.")
    print("  Limitations: higher chemical/resin cost; resin regeneration;")
    print("  sensitivity to fouling; not a bulk high-hardness solution.")

    print("\nSelection note: choose lime-soda for large, high-hardness flows;")
    print("zeolite for simple automated softening; ion exchange for low")
    print("residual hardness or high-purity polishing.")


def show_principles():
    """Display working principles and advantages in more detail."""
    print("\n" + "=" * 74)
    print("WORKING PRINCIPLES AND ADVANTAGES")
    print("=" * 74)
    print("""
LIME-SODA SOFTENING
  Lime (Ca(OH)2) is added to precipitate magnesium hydroxide and to
  convert bicarbonate to carbonate. Soda (Na2CO3) then precipitates
  calcium as calcium carbonate. The soft water is separated from the
  sludge. Advantages: economical for large flows, well understood, and
  effective at high hardness. Limitations: sludge production, chemical
  storage, and pH control.

ZEOLITE SOFTENING
  A sodium-loaded zeolite bed exchanges Na+ ions for Ca2+ and Mg2+.
  When the zeolite is exhausted, it is regenerated with brine. Advantages:
  automatic operation, compact size, and no sludge. Limitations: salt
  use, zeolite fouling, and limited capacity for very hard water.

ION EXCHANGE
  Cation-resin beds exchange metal ions for H+ or Na+; anion-resin beds
  exchange anions for OH- to produce demineralized water. Advantages:
  very low residual hardness and high purity. Limitations: higher cost,
  regeneration chemicals, and fouling/ maintenance requirements.
""")


def run():
    """Interactive menu for Assignment 2."""
    while True:
        print("\n" + "=" * 74)
        print("ASSIGNMENT 2: BOILER WATER TREATMENT AND SOFTENING")
        print("=" * 74)
        print("1. Calculate lime and soda requirement (Lime-Soda)")
        print("2. Compare Lime-Soda, Zeolite and Ion Exchange")
        print("3. Working principles and advantages")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            calculate_and_show()
        elif choice == "2":
            show_comparison()
            pause()
        elif choice == "3":
            show_principles()
            pause()
        elif choice == "4":
            print("\nExiting Assignment 2. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 2.")