"""
Assignment 5: Periodic Properties and Electronic Configuration
Subject: Engineering Chemistry
Student: Shyam Singh
Class: CSE Section C
Faculty: Dr. Swati Dubey
"""

# Aufbau (Madelung) order: orbital, electron capacity.
AUFBAU_ORDER = [
    ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
    ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
    ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6),
]

# First 20 elements: Z, symbol, name, atomic mass, category, group, period, block.
ELEMENT_DATA = [
    (1, "H", "Hydrogen", 1.008, "Nonmetal", 1, 1, "s"),
    (2, "He", "Helium", 4.003, "Noble gas", 18, 1, "s"),
    (3, "Li", "Lithium", 6.94, "Alkali metal", 1, 2, "s"),
    (4, "Be", "Beryllium", 9.012, "Alkaline earth metal", 2, 2, "s"),
    (5, "B", "Boron", 10.81, "Metalloid", 13, 2, "p"),
    (6, "C", "Carbon", 12.011, "Nonmetal", 14, 2, "p"),
    (7, "N", "Nitrogen", 14.007, "Nonmetal", 15, 2, "p"),
    (8, "O", "Oxygen", 15.999, "Nonmetal", 16, 2, "p"),
    (9, "F", "Fluorine", 18.998, "Nonmetal", 17, 2, "p"),
    (10, "Ne", "Neon", 20.180, "Noble gas", 18, 2, "p"),
    (11, "Na", "Sodium", 22.990, "Alkali metal", 1, 3, "s"),
    (12, "Mg", "Magnesium", 24.305, "Alkaline earth metal", 2, 3, "s"),
    (13, "Al", "Aluminium", 26.982, "Post-transition metal", 13, 3, "p"),
    (14, "Si", "Silicon", 28.085, "Metalloid", 14, 3, "p"),
    (15, "P", "Phosphorus", 30.974, "Nonmetal", 15, 3, "p"),
    (16, "S", "Sulfur", 32.06, "Nonmetal", 16, 3, "p"),
    (17, "Cl", "Chlorine", 35.45, "Nonmetal", 17, 3, "p"),
    (18, "Ar", "Argon", 39.95, "Noble gas", 18, 3, "p"),
    (19, "K", "Potassium", 39.098, "Alkali metal", 1, 4, "s"),
    (20, "Ca", "Calcium", 40.078, "Alkaline earth metal", 2, 4, "s"),
]

# Symbols for elements 1-118, used when an atomic number outside the
# first-20 database is entered. Names are available for the first 20.
SYMBOLS_1_118 = [
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb",
    "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th",
    "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
]


def read_int(prompt, minimum, maximum):
    """Read an integer and keep asking until it is in range."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  [Error] Please enter a whole number.")
            continue
        if value < minimum or value > maximum:
            print(f"  [Error] Please enter a number between {minimum} and {maximum}.")
            continue
        return value


def pause():
    """Wait for the user before returning to the menu."""
    input("\nPress Enter to return to the menu...")


def generate_configuration(z):
    """Return a list of (orbital, count) using the Aufbau order."""
    electrons = []
    remaining = z
    for orbital, capacity in AUFBAU_ORDER:
        if remaining <= 0:
            break
        count = min(capacity, remaining)
        electrons.append((orbital, count))
        remaining -= count
    return electrons


def format_configuration(electrons):
    """Format (orbital, count) pairs as a plain-text configuration."""
    return " ".join(f"{orbital}{count}" for orbital, count in electrons)


def orbital_n(orbital):
    """Return the principal quantum number of an orbital label."""
    return int(orbital[0])


def orbital_type(orbital):
    """Return s, p, d or f for an orbital label."""
    return orbital[-1]


def classify_block(block):
    """Classify an element from its last-filled block."""
    if block in ("s", "p"):
        return "Representative (main-group) element"
    if block == "d":
        return "Transition element"
    if block == "f":
        return "Inner-transition element"
    return "Unknown"


def calculate_period_block_valence(electrons):
    """Return period, block, valence electrons and classification."""
    counts = {(orbital_n(o), orbital_type(o)): count for o, count in electrons}
    period = max(orbital_n(o) for o, _ in electrons)
    block = orbital_type(electrons[-1][0])

    if block in ("s", "p"):
        valence = sum(count for (n, _), count in counts.items() if n == period)
    elif block == "d":
        ns = counts.get((period, "s"), 0)
        d = counts.get((period - 1, "d"), 0)
        valence = ns + d
    else:  # f-block
        ns = counts.get((period, "s"), 0)
        d = counts.get((period - 1, "d"), 0)
        f = counts.get((period - 2, "f"), 0)
        valence = ns + d + f

    return period, block, valence, classify_block(block)


def database_first_20():
    """Build the first-20 database with configuration and valence data."""
    database = []
    for z, symbol, name, mass, category, group, period, block in ELEMENT_DATA:
        electrons = generate_configuration(z)
        config = format_configuration(electrons)
        _, _, valence, classification = calculate_period_block_valence(electrons)
        database.append({
            "z": z, "symbol": symbol, "name": name, "mass": mass,
            "category": category, "group": group, "period": period,
            "block": block, "config": config, "valence": valence,
            "classification": classification,
        })
    return database


def show_database():
    """Display the first-20 element database."""
    database = database_first_20()
    print("\n" + "=" * 110)
    print("DATABASE OF THE FIRST 20 ELEMENTS")
    print("=" * 110)
    print(f"{'Z':<4}{'Symbol':<8}{'Name':<16}{'Category':<26}"
          f"{'Group':<7}{'Period':<8}{'Block':<7}{'Valence':<9}")
    print("-" * 110)
    for element in database:
        print(f"{element['z']:<4}{element['symbol']:<8}{element['name']:<16}"
              f"{element['category']:<26}{element['group']:<7}"
              f"{element['period']:<8}{element['block']:<7}"
              f"{element['valence']:<9}")

    print("\nElectronic configurations (Aufbau order):")
    print("-" * 110)
    for element in database:
        print(f"{element['z']:>2} {element['symbol']:<3} {element['config']}")

    print("\nNote: the configuration follows the Madelung/Aufbau order.")
    print("Actual atoms can show exceptions (for example Cr and Cu).")


def describe_atomic_number(z):
    """Return a description for any atomic number from 1 to 118."""
    electrons = generate_configuration(z)
    config = format_configuration(electrons)
    period, block, valence, classification = calculate_period_block_valence(electrons)

    if 1 <= z <= 20:
        element = next(e for e in database_first_20() if e["z"] == z)
        symbol = element["symbol"]
        name = element["name"]
        mass = element["mass"]
        category = element["category"]
        group = element["group"]
    else:
        symbol = SYMBOLS_1_118[z - 1]
        name = "Not in the first-20 database"
        mass = "Not in the first-20 database"
        category = "Not in the first-20 database"
        group = "Not in the first-20 database"

    print("\n" + "=" * 74)
    print(f"ATOMIC NUMBER {z}: {symbol} ({name})")
    print("=" * 74)
    print(f"Electronic configuration (Aufbau) : {config}")
    print(f"Period                            : {period}")
    print(f"Block                             : {block}-block")
    print(f"Valence electrons                 : {valence}")
    print(f"Classification                    : {classification}")
    print(f"Atomic mass / category / group    : {mass} / {category} / {group}")

    if z > 20:
        print("\nNote: only the first-20 element database is included.")
        print("The symbol and periodic properties are generated for Z = 1-118.")
    print("\nAssumptions and limitations:")
    print("  * The Aufbau/Madelung order is used, as requested.")
    print("  * Real configurations can deviate from this order for some")
    print("    transition and inner-transition elements (for example Cr, Cu,")
    print("    La and Ce). The program shows the Aufbau result, not the")
    print("    experimentally corrected configuration.")
    print("  * 'Valence electrons' uses outermost-shell electrons for")
    print("    representative elements and ns + (n-1)d electrons for")
    print("    transition elements. For inner-transition elements it includes")
    print("    ns, (n-1)d and (n-2)f electrons; this is an outer-electron")
    print("    count, not a claim about every possible oxidation state.")


def show_method_notes():
    """Display Aufbau order, classification rules and assumptions."""
    print("\n" + "=" * 74)
    print("AUFBAU ORDER AND CLASSIFICATION RULES")
    print("=" * 74)
    print("""
Electrons fill orbitals in the Aufbau (Madelung) order:
  1s < 2s < 2p < 3s < 3p < 4s < 3d < 4p < 5s < 4d < 5p < 6s
  < 4f < 5d < 6p < 7s < 5f < 6d < 7p

Capacities: s = 2, p = 6, d = 10, f = 14.

Period: highest principal quantum number (n) occupied.
Block: s, p, d or f of the last subshell filled.
Classification:
  * s- and p-block: representative (main-group) elements.
  * d-block: transition elements.
  * f-block: inner-transition elements.

Valence electrons:
  * Representative elements: electrons in the outermost shell.
  * Transition elements: ns + (n-1)d electrons (common count).
  * Inner-transition elements: ns + (n-1)d + (n-2)f electrons
    (outer-electron count; oxidation states vary).

Limitations:
  * The Aufbau order is an approximation. Actual configurations show
    exceptions such as Cr (3d5 4s1) and Cu (3d10 4s1).
  * For lanthanides/actinides, the distinction between 4f/5f, 5d/6d and
    ns occupancy can be subtle; the program uses the Aufbau order.
  * The first-20 database includes names, masses, categories and groups;
    elements 21-118 are identified by symbol and calculated properties.
""")


def run():
    """Interactive menu for Assignment 5."""
    while True:
        print("\n" + "=" * 74)
        print("ASSIGNMENT 5: PERIODIC PROPERTIES AND ELECTRONIC CONFIGURATION")
        print("=" * 74)
        print("1. Determine properties for an atomic number")
        print("2. Show the database of the first 20 elements")
        print("3. Show Aufbau order, classification rules and assumptions")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            z = read_int("Enter atomic number (1-118): ", 1, 118)
            describe_atomic_number(z)
            pause()
        elif choice == "2":
            show_database()
            pause()
        elif choice == "3":
            show_method_notes()
            pause()
        elif choice == "4":
            print("\nExiting Assignment 5. Thank you.")
            break
        else:
            print("\n[Error] Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Assignment 5.")