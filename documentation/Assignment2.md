# Assignment 2: Boiler Water Treatment and Softening


Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
Subject: Engineering Chemistry
Course: B.Tech CSE, Semester 1


## 1. Problem Statement

To calculate lime and soda requirements for boiler-water softening, accept water
volume and calcium/magnesium salt data, and create a menu-driven comparison of
Lime-Soda, Zeolite and Ion Exchange processes with working principles and
advantages.

## 2. Objective

To apply stoichiometry to lime-soda softening, understand the roles of lime and
soda, and compare alternative softening processes for practical boiler-water
treatment.

## 3. Chemistry Theory

In lime-soda softening, Ca(OH)2 precipitates Mg2+ as Mg(OH)2 and converts
bicarbonate to carbonate; Na2CO3 precipitates Ca2+ as CaCO3. The reactions are:

    Ca2+ + CO3^2- -> CaCO3(s)
    Mg2+ + Ca(OH)2 -> Mg(OH)2(s) + Ca2+
    2HCO3^- + Ca(OH)2 -> CO3^2- + 2H2O + Ca2+

Zeolite softening uses a sodium-form mineral resin that exchanges Na+ for Ca2+/
Mg2+; regeneration uses brine. Ion exchange uses resin beads to exchange metal
ions for H+ or Na+ and can produce very low residual hardness. Hardness is
conveniently expressed as CaCO3 equivalent.

## 4. Formula Used

Moles of salt = mass / molar mass
Moles of Ca2+ = moles of calcium salt
Moles of Mg2+ = moles of magnesium salt

Hardness as CaCO3:
    CaCO3 mass = moles of Ca2+ or Mg2+ x 100.09

Lime:
    Ca(OH)2 for temporary hardness = temporary CaCO3 moles x 74.09
    Ca(OH)2 for magnesium = moles Mg2+ x 74.09
    Total lime = sum of the two

Soda:
    Na2CO3 for calcium = moles Ca2+ x 105.99

The program uses 74.09 g/mol for Ca(OH)2 and 105.99 g/mol for Na2CO3.

## 5. Algorithm (Step by Step)

1. Start the program and display the Assignment 2 menu.
2. Choose lime-soda calculation, process comparison, or principles/advantages.
3. For calculation, read and validate water volume (greater than zero).
4. Read and validate the calcium salt key and mass.
5. Read and validate the magnesium salt key and mass.
6. Read and validate bicarbonate concentration as CaCO3 (non-negative).
7. Convert salt masses to moles of Ca2+ and Mg2+.
8. Calculate temporary, permanent and total hardness as CaCO3.
9. Calculate lime for temporary hardness and for magnesium removal.
10. Calculate soda requirement for calcium.
11. Display masses, stoichiometry and assumptions.
12. Return to the menu or exit.

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display main menu/]
    B --> C{Choice?}
    C -->|1| D[/Read water volume/]
    D --> E[/Select calcium salt and mass/]
    E --> F[/Select magnesium salt and mass/]
    F --> G[/Read bicarbonate as CaCO3/]
    G --> H[/Calculate moles and hardness/]
    H --> I[/Calculate lime and soda requirements/]
    I --> J[/Display chemical requirements/]
    J --> K([Return to menu])
    C -->|2| L[/Compare Lime-Soda, Zeolite and Ion Exchange/]
    L --> M[/Display principles, advantages and limitations/]
    M --> K
    C -->|3| N[/Display working principles and advantages/]
    N --> K
    C -->|4| O([End])
    K --> B
```

## 7. Complete Python Source Code

The complete source is also available in the project file `assignment2.py`.

```python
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
```

## 8. Test Cases

Minimum three test cases are provided. Each test case was executed with the
program; the verification result is shown.

['### Test 1: TC1: Realistic lime-soda calculation\n\n**Input sequence:**\n\n```text\n1\n100\nCACL2\n10\nMGSO4\n5\n100\n\n4\n```\n\n**Expected output (key lines):**\n\n```text\nMoles of Ca2+                      : 0.090106 mol\nTotal lime requirement           : 10.480 g Ca(OH)2\nSoda requirement for calcium     : 9.550 g Na2CO3```\n\n**Verification:** PASS\n', '### Test 2: TC2: Process comparison\n\n**Input sequence:**\n\n```text\n2\n\n4\n```\n\n**Expected output (key lines):**\n\n```text\nLIME-SODA PROCESS\nZEOLITE PROCESS\nION-EXCHANGE PROCESS```\n\n**Verification:** PASS\n', '### Test 3: TC3: Invalid salt-key recovery\n\n**Input sequence:**\n\n```text\n1\n100\nNACL\nCACL2\n10\nMGSO4\n5\n100\n\n4\n```\n\n**Expected output (key lines):**\n\n```text\n[Error] Please enter one of: CACL2, CASO4\nMoles of Ca2+                      : 0.090106 mol```\n\n**Verification:** PASS\n']

## 9. Sample Output

The following is an actual run using the sample input for this assignment.

```text

==========================================================================
ASSIGNMENT 2: BOILER WATER TREATMENT AND SOFTENING
==========================================================================
1. Calculate lime and soda requirement (Lime-Soda)
2. Compare Lime-Soda, Zeolite and Ion Exchange
3. Working principles and advantages
4. Exit
Enter your choice (1-4): 
--- LIME-SODA REQUIREMENT CALCULATION ---
Water volume (L): 
Calcium salt selection:

Select the calcium salt:
  CACL2    - Calcium chloride, CaCl2
  CASO4    - Calcium sulfate, CaSO4
Enter salt key: Mass of Calcium chloride, CaCl2 (g): 
Magnesium salt selection:

Select the magnesium salt:
  MGSO4    - Magnesium sulfate, MgSO4
  MGC2     - Magnesium chloride, MgCl2
Enter salt key: Mass of Magnesium sulfate, MgSO4 (g): Bicarbonate concentration as CaCO3 (mg/L): 
==========================================================================
BOILER WATER TREATMENT: LIME-SODA CALCULATION
==========================================================================
Water volume                       : 100.00 L
Calcium salt                       : Calcium chloride, CaCl2 (CACL2)
Calcium salt mass                  : 10.000 g
Moles of Ca2+                      : 0.090106 mol
Calcium as CaCO3                   : 9.019 g
Magnesium salt                     : Magnesium sulfate, MgSO4 (MGSO4)
Magnesium salt mass                : 5.000 g
Moles of Mg2+                      : 0.041539 mol
Magnesium as CaCO3                 : 4.158 g
Bicarbonate (as CaCO3)             : 100.00 mg/L
Temporary hardness                 : 10.000 g as CaCO3
Permanent hardness                 : 13.176 g as CaCO3
Total hardness                     : 23.176 g as CaCO3

Chemical requirements:
  Lime for temporary hardness      : 7.402 g Ca(OH)2
  Lime for magnesium removal       : 3.078 g Ca(OH)2
  Total lime requirement           : 10.480 g Ca(OH)2 (0.0105 kg)
  Soda requirement for calcium     : 9.550 g Na2CO3 (0.0096 kg)

Stoichiometry used:
  Ca2+ + CO3^2- -> CaCO3(s)          (1 mol Na2CO3 per mol Ca2+)
  Mg2+ + Ca(OH)2 -> Mg(OH)2(s) + Ca2+ (1 mol Ca(OH)2 per mol Mg2+)
  2HCO3^- + Ca(OH)2 -> CO3^2- + 2H2O + Ca2+ (1 mol Ca(OH)2 per mol CaCO3-equivalent bicarbonate)

Assumptions and limitations:
  * The calcium and magnesium salts are chloride or sulfate salts;
    they contribute permanent hardness.
  * Temporary hardness is represented only by the supplied bicarbonate.
  * Lime is assumed to be sufficient to precipitate all magnesium.
  * Soda is assumed to be required only for calcium; any excess
    magnesium would need additional soda after lime deficiency.
  * Reactions are assumed to go to completion with no side reactions,
    coprecipitation or carryover losses.

Press Enter to return to the menu...
==========================================================================
ASSIGNMENT 2: BOILER WATER TREATMENT AND SOFTENING
==========================================================================
1. Calculate lime and soda requirement (Lime-Soda)
2. Compare Lime-Soda, Zeolite and Ion Exchange
3. Working principles and advantages
4. Exit
Enter your choice (1-4): 
Exiting Assignment 2. Thank you.

```

## 10. Result and Conclusion

The corrected stoichiometry gives 0.090106 mol Ca2+ and 0.041539 mol Mg2+ for
the test salts. The total lime requirement is 10.480 g Ca(OH)2 and the soda
requirement is 9.550 g Na2CO3 under the stated assumptions. The comparison
section explains the principles, advantages and limitations of all three
processes. Invalid salt keys are rejected without crashing the program.

## 11. Engineering Applications

Boiler feedwater treatment, cooling-water softening, industrial process-water
preparation, domestic water softeners, and pretreatment for reverse osmosis or
steam systems.

---

## Notes and Assumptions

The calcium and magnesium salts are chloride or sulfate salts and contribute
permanent hardness. Temporary hardness is represented only by the supplied
bicarbonate. Lime is assumed sufficient to precipitate all magnesium; soda is
assumed required only for calcium. Reactions are assumed complete, with no
side reactions, coprecipitation or carryover losses. The program is a
stoichiometric estimate, not a plant design.

## Files

- `assignment2.py`: runnable Python program.
- `main.py`: menu-driven launcher for all assignments.
- This document: problem statement, theory, formulas, algorithm, flowchart,
  source code, test cases, sample output, result and applications.
