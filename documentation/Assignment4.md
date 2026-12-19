# Assignment 4: Polymer Classification and Identification


Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
Subject: Engineering Chemistry
Course: B.Tech CSE, Semester 1


## 1. Problem Statement

To classify and identify polymers including PVC, PMMA, Teflon, Nylon-6,
Nylon-6,6, Polyester, Phenol-formaldehyde, Urea-formaldehyde, Buna-N and
Buna-S; identify thermoplastic, thermosetting or elastomer type where applicable;
display monomers, properties and applications; and include biodegradable polymer
identification separately.

## 2. Objective

To organize polymer data by classification, structure and use, and to distinguish
commodity polymers from separately identified biodegradable polymers.

## 3. Chemistry Theory

Thermoplastics soften on heating and can be reshaped; thermosetting polymers
cross-link and do not melt on reheating. Elastomers are elastic polymers, often
vulcanized. Addition polymers such as PVC, PMMA, PTFE and polyisoprene-like
rubbers form from alkene monomers; condensation polymers such as Nylon-6,6,
Polyester and Phenol-formaldehyde form with elimination of a small molecule.
Buna-N and Buna-S are diene-based elastomers. Biodegradability depends on
structure, molecular weight, additives and disposal environment; commodity
grades may be persistent even when related polymers are biodegradable.

## 4. Formula Used

No numerical formula is required. The program uses classification rules:

    Thermoplastic: softens on heating, can be reshaped.
    Thermosetting: cross-linked, does not melt on reheating.
    Elastomer: elastic, often vulcanized.

Biodegradability is a qualitative property determined by polymer structure and
environmental conditions, not by a single calculated value.

## 5. Algorithm (Step by Step)

1. Start the program and display the Assignment 4 menu.
2. Choose database display, single-polymer search, biodegradable identification,
   classification summary, or exit.
3. For database display, print a compact table of all ten polymers.
4. For search, read a number or a name substring; handle one or multiple matches.
5. Display the selected polymer's classification, monomers, properties,
   applications and biodegradability note.
6. For biodegradable identification, list the ten polymers with their notes and
   separately list PLA, PHA, PBS, starch blends and natural polymer materials.
7. For classification, group thermoplastics, thermosetting polymers and
   elastomers.
8. Return to the menu or exit.

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display main menu/]
    B --> C{Choice?}
    C -->|1| D[/Display compact polymer database/]
    D --> E([Return to menu])
    C -->|2| F[/Read search number or name/]
    F --> G{Match found?}
    G -->|No| H[/Display error/]
    H --> E
    G -->|Yes| I{One match?}
    I -->|No| J[/List matches and read selection/]
    J --> K[/Display polymer profile/]
    I -->|Yes| K
    K --> E
    C -->|3| L[/Display biodegradable identification/]
    L --> M[/List ten polymers and separate biodegradable polymers/]
    M --> E
    C -->|4| N[/Display classification summary/]
    N --> E
    C -->|5| O([End])
    E --> B
```

## 7. Complete Python Source Code

The complete source is also available in the project file `assignment4.py`.

```python
"""
Assignment 4: Polymer Classification and Identification
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

POLYMERS = [
    {
        "number": 1,
        "name": "Polyvinyl chloride (PVC)",
        "type": "Thermoplastic",
        "monomers": "Vinyl chloride (CH2=CHCl)",
        "properties": "Flexible when plasticized; rigid when unplasticized; good chemical resistance; inexpensive; durable.",
        "applications": "Water pipes, fittings, cable insulation, flooring, window frames, synthetic leather.",
        "biodegradable": "No (persistent commodity polymer).",
    },
    {
        "number": 2,
        "name": "Poly(methyl methacrylate) (PMMA)",
        "type": "Thermoplastic",
        "monomers": "Methyl methacrylate (CH2=C(CH3)COOCH3)",
        "properties": "Transparent, rigid, high clarity, weather resistant, easy to machine.",
        "applications": "Acrylic sheets, lenses, optical elements, paints, coatings, jewelry.",
        "biodegradable": "No (not readily biodegradable).",
    },
    {
        "number": 3,
        "name": "Poly(tetrafluoroethylene) (PTFE / Teflon)",
        "type": "Thermoplastic",
        "monomers": "Tetrafluoroethylene (CF2=CF2)",
        "properties": "Chemically inert, low friction, high temperature resistance, non-stick surface.",
        "applications": "Non-stick coatings, seals, gaskets, chemical tubing, laboratoryware.",
        "biodegradable": "No (very persistent).",
    },
    {
        "number": 4,
        "name": "Nylon-6",
        "type": "Thermoplastic",
        "monomers": "Caprolactam (ring-opening polymerization)",
        "properties": "High strength, toughness, abrasion resistance, low friction, good elasticity.",
        "applications": "Fibers, ropes, gears, bearings, automotive parts, brush bristles.",
        "biodegradable": "No (persistent engineering polymer).",
    },
    {
        "number": 5,
        "name": "Nylon-6,6",
        "type": "Thermoplastic",
        "monomers": "Adipic acid + hexamethylenediamine",
        "properties": "High strength and stiffness, abrasion resistance, good dimensional stability.",
        "applications": "Textiles, ropes, bristles, engineering plastics, automotive components.",
        "biodegradable": "No (persistent engineering polymer).",
    },
    {
        "number": 6,
        "name": "Polyester (PET)",
        "type": "Thermoplastic",
        "monomers": "Terephthalic acid + ethylene glycol",
        "properties": "Strength, wrinkle resistance, clarity, good dimensional stability; depends on grade.",
        "applications": "Textiles, bottles, films, fibers, packaging.",
        "biodegradable": "No for PET; some polyesters such as PLA/PBS are biodegradable.",
    },
    {
        "number": 7,
        "name": "Phenol-formaldehyde (Bakelite)",
        "type": "Thermosetting",
        "monomers": "Phenol + formaldehyde",
        "properties": "Hard, brittle, heat and acid resistant, good electrical insulation.",
        "applications": "Electrical switches, handles, laminates, adhesives, laboratoryware.",
        "biodegradable": "No (cross-linked thermoset).",
    },
    {
        "number": 8,
        "name": "Urea-formaldehyde (UF)",
        "type": "Thermosetting",
        "monomers": "Urea + formaldehyde",
        "properties": "Hard, rigid, pale, good adhesive strength; can yellow on heating.",
        "applications": "Plywood/particleboard adhesives, laminates, decorative articles, textiles.",
        "biodegradable": "No (cross-linked thermoset; some grades are not readily biodegradable).",
    },
    {
        "number": 9,
        "name": "Buna-N (Nitrile rubber, NBR)",
        "type": "Elastomer (usually vulcanized thermoset; thermoplastic grades exist)",
        "monomers": "Acrylonitrile + butadiene",
        "properties": "Good oil/fuel resistance, abrasion resistance, moderate low-temperature properties; depends on acrylonitrile content.",
        "applications": "Hoses, gaskets, seals, conveyor belts, automotive o-rings.",
        "biodegradable": "No (vulcanized elastomer).",
    },
    {
        "number": 10,
        "name": "Buna-S (Styrene-butadiene rubber, SBR)",
        "type": "Elastomer (usually vulcanized thermoset; thermoplastic grades exist)",
        "monomers": "Butadiene + styrene",
        "properties": "Good abrasion resistance, moderate tensile strength, water/oil resistance varies with composition.",
        "applications": "Tires, footwear, hoses, conveyor belts, athletic shoes.",
        "biodegradable": "No (vulcanized elastomer).",
    },
]

BIODEGRADABLE_POLYMERS = [
    {"name": "Polylactic acid (PLA)", "source": "Corn/starch-derived lactic acid", "note": "Biobased and biodegradable under industrial composting conditions."},
    {"name": "Polyhydroxyalkanoates (PHA)", "source": "Microbial fermentation", "note": "Biodegradable in soil and marine environments, depending on grade."},
    {"name": "Poly(butylene succinate) (PBS)", "source": "Petrochemical or biobased succinic acid", "note": "Biodegradable polyester; used in packaging."},
    {"name": "Starch-based blends", "source": "Starch + synthetic or natural polyesters", "note": "Biodegradability depends on formulation and conditions."},
    {"name": "Cellulose and chitin materials", "source": "Natural polymers", "note": "Naturally biodegradable; processed materials depend on additives."},
]


def read_choice(prompt, options):
    """Read a menu choice and keep asking until it is valid."""
    while True:
        choice = input(prompt).strip()
        if choice in options:
            return choice
        print(f"  [Error] Please enter one of: {', '.join(options)}")


def pause():
    """Wait for the user before returning to the menu."""
    input("\nPress Enter to return to the menu...")


def short_name(polymer):
    """Return a compact name for the database table."""
    numbers = {
        1: "PVC",
        2: "PMMA",
        3: "PTFE (Teflon)",
        6: "Polyester (PET)",
        7: "Phenol-formaldehyde",
        8: "Urea-formaldehyde",
        9: "Buna-N (NBR)",
        10: "Buna-S (SBR)",
    }
    return numbers.get(polymer["number"], polymer["name"])


def short_type(polymer):
    """Return a compact polymer class for the database table."""
    if polymer["type"].startswith("Elastomer"):
        return "Elastomer"
    return polymer["type"]


def short_biodegradable(polymer):
    """Return a compact biodegradability note for the database table."""
    text = polymer["biodegradable"]
    if text.startswith("No for PET"):
        return "No for PET"
    if text.startswith("No (cross-linked thermoset; some"):
        return "No (some grades)"
    return text.split(".")[0]


def show_all():
    """Display a compact table of all polymers."""
    print("\n" + "=" * 96)
    print("POLYMER DATABASE")
    print("=" * 96)
    print(f"{'No.':<5}{'Name':<32}{'Type':<18}{'Biodegradable?':<24}")
    print("-" * 96)
    for polymer in POLYMERS:
        print(f"{polymer['number']:<5}{short_name(polymer):<32}"
              f"{short_type(polymer):<18}{short_biodegradable(polymer):<24}")
    print("\nUse option 2 to see full monomers, properties and applications.")
    print("Use option 3 for detailed biodegradable-polymer notes.")


def show_one():
    """Display one polymer by number or name."""
    print("\n--- DISPLAY ONE POLYMER ---")
    print("Enter a number (1-10) or part of the polymer name.")
    query = input("Search: ").strip()
    if not query:
        print("  [Error] Search cannot be empty.")
        pause()
        return

    matches = []
    if query.isdigit():
        number = int(query)
        if 1 <= number <= len(POLYMERS):
            matches = [p for p in POLYMERS if p["number"] == number]
    else:
        lowered = query.lower()
        matches = [p for p in POLYMERS if lowered in p["name"].lower()]

    if not matches:
        print("  [Error] No polymer found. Try a different name or number.")
        pause()
        return

    if len(matches) > 1:
        print("\nMultiple matches:")
        for polymer in matches:
            print(f"  {polymer['number']:2d}. {polymer['name']}")
        selection = input("\nEnter the number to display: ").strip()
        matches = [p for p in matches if str(p["number"]) == selection]
        if not matches:
            print("  [Error] No polymer selected.")
            pause()
            return

    polymer = matches[0]
    print("\n" + "=" * 74)
    print(f"POLYMER PROFILE: {polymer['name']}")
    print("=" * 74)
    print(f"Classification        : {polymer['type']}")
    print(f"Monomer(s)            : {polymer['monomers']}")
    print(f"Properties            : {polymer['properties']}")
    print(f"Applications          : {polymer['applications']}")
    print(f"Biodegradability      : {polymer['biodegradable']}")


def show_biodegradable():
    """Identify biodegradable polymers separately from the commodity list."""
    print("\n" + "=" * 74)
    print("BIODEGRADABLE POLYMER IDENTIFICATION")
    print("=" * 74)
    print("Biodegradability depends on polymer structure, molecular weight,")
    print("additives and the disposal environment. A commodity polymer may")
    print("be persistent even if a related polymer is biodegradable.")
    print("\nThe ten assignment polymers:")
    print("-" * 74)
    for polymer in POLYMERS:
        print(f"{polymer['number']:2d}. {polymer['name']}")
        print(f"    {polymer['biodegradable']}")

    print("\nSeparately identified biodegradable polymers:")
    print("-" * 74)
    for polymer in BIODEGRADABLE_POLYMERS:
        print(f"* {polymer['name']}")
        print(f"  Source: {polymer['source']}")
        print(f"  Note  : {polymer['note']}")

    print("\nNote: PLA, PHA, PBS and starch blends are not part of the ten")
    print("commodity polymers above; they are included here as separate")
    print("examples of biodegradable polymers.")


def show_classification():
    """Show thermoplastic, thermoset and elastomer summaries."""
    thermoplastics = [p for p in POLYMERS if p["type"] == "Thermoplastic"]
    thermosets = [p for p in POLYMERS if p["type"] == "Thermosetting"]
    elastomers = [p for p in POLYMERS if p["type"].startswith("Elastomer")]

    print("\n" + "=" * 74)
    print("CLASSIFICATION SUMMARY")
    print("=" * 74)
    print("\nThermoplastics (soften on heating, can be reshaped):")
    for polymer in thermoplastics:
        print(f"  - {polymer['name']}")

    print("\nThermosetting polymers (cross-linked, do not melt on reheating):")
    for polymer in thermosets:
        print(f"  - {polymer['name']}")

    print("\nElastomers (elastic polymers; usually vulcanized):")
    for polymer in elastomers:
        print(f"  - {polymer['name']}")

    print("\nNote: some elastomers are available as thermoplastic elastomers")
    print("(TPE), which behave differently from vulcanized rubber.")


def run():
    """Interactive menu for Assignment 4."""
    while True:
        print("\n" + "=" * 74)
        print("ASSIGNMENT 4: POLYMER CLASSIFICATION AND IDENTIFICATION")
        print("=" * 74)
        print("1. Show all polymers")
        print("2. Display one polymer by number or name")
        print("3. Biodegradable polymer identification")
        print("4. Classification summary")
        print("5. Exit")
        choice = read_choice("Enter your choice (1-5): ", ["1", "2", "3", "4", "5"])

        if choice == "1":
            show_all()
            pause()
        elif choice == "2":
            show_one()
        elif choice == "3":
            show_biodegradable()
            pause()
        elif choice == "4":
            show_classification()
            pause()
        else:
            print("\nExiting Assignment 4. Thank you.")
            break


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 4.")
```

## 8. Test Cases

Minimum three test cases are provided. Each test case was executed with the
program; the verification result is shown.

['### Test 1: TC1: Display full polymer database\n\n**Input sequence:**\n\n```text\n1\n\n5\n```\n\n**Expected output (key lines):**\n\n```text\nPVC\nNylon-6,6\nBuna-S (SBR)```\n\n**Verification:** PASS\n', '### Test 2: TC2: Search and display Nylon-6\n\n**Input sequence:**\n\n```text\n2\nnylon\n4\n3\n\n4\n\n5\n```\n\n**Expected output (key lines):**\n\n```text\nPOLYMER PROFILE: Nylon-6\nCaprolactam```\n\n**Verification:** PASS\n', '### Test 3: TC3: Biodegradable polymer identification\n\n**Input sequence:**\n\n```text\n3\n\n4\n\n5\n```\n\n**Expected output (key lines):**\n\n```text\nBIODEGRADABLE POLYMER IDENTIFICATION\nPolylactic acid (PLA)\nnot part of the ten```\n\n**Verification:** PASS\n']

## 9. Sample Output

The following is an actual run using the sample input for this assignment.

```text

==========================================================================
ASSIGNMENT 4: POLYMER CLASSIFICATION AND IDENTIFICATION
==========================================================================
1. Show all polymers
2. Display one polymer by number or name
3. Biodegradable polymer identification
4. Classification summary
5. Exit
Enter your choice (1-5): 
================================================================================================
POLYMER DATABASE
================================================================================================
No.  Name                            Type              Biodegradable?          
------------------------------------------------------------------------------------------------
1    PVC                             Thermoplastic     No (persistent commodity polymer)
2    PMMA                            Thermoplastic     No (not readily biodegradable)
3    PTFE (Teflon)                   Thermoplastic     No (very persistent)    
4    Nylon-6                         Thermoplastic     No (persistent engineering polymer)
5    Nylon-6,6                       Thermoplastic     No (persistent engineering polymer)
6    Polyester (PET)                 Thermoplastic     No for PET              
7    Phenol-formaldehyde             Thermosetting     No (cross-linked thermoset)
8    Urea-formaldehyde               Thermosetting     No (some grades)        
9    Buna-N (NBR)                    Elastomer         No (vulcanized elastomer)
10   Buna-S (SBR)                    Elastomer         No (vulcanized elastomer)

Use option 2 to see full monomers, properties and applications.
Use option 3 for detailed biodegradable-polymer notes.

Press Enter to return to the menu...
==========================================================================
ASSIGNMENT 4: POLYMER CLASSIFICATION AND IDENTIFICATION
==========================================================================
1. Show all polymers
2. Display one polymer by number or name
3. Biodegradable polymer identification
4. Classification summary
5. Exit
Enter your choice (1-5): 
Exiting Assignment 4. Thank you.

```

## 10. Result and Conclusion

The program contains all ten requested polymers with classification, monomers,
properties, applications and biodegradability notes. It supports database display,
name/number search, separate biodegradable-polymer identification and a
classification summary. The data are educational and grade-dependent; they should
not be used as a substitute for supplier specifications or degradation testing.

## 11. Engineering Applications

Packaging, fibers and textiles, automotive parts, electrical insulation, pipes
and fittings, adhesives, laminates, tires, footwear, and medical/optical devices
depending on the specific polymer and grade.

---

## Notes and Assumptions

The data describe common commodity grades. Buna-N and Buna-S are usually
vulcanized elastomers, but thermoplastic elastomer grades exist. Polyester
biodegradability depends on the type: PET is generally not readily biodegradable,
while PLA/PBS are biodegradable under suitable conditions. Biodegradability
depends on temperature, moisture, microbial activity and additives. The program
does not perform experimental degradation testing.

## Files

- `assignment4.py`: runnable Python program.
- `main.py`: menu-driven launcher for all assignments.
- This document: problem statement, theory, formulas, algorithm, flowchart,
  source code, test cases, sample output, result and applications.
