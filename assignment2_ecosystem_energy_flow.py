"""
ES-301 | Assignment 2
Ecosystem Analysis - Food Chain and Energy Flow
Run: python assignment2_ecosystem_energy_flow.py
Optional graph dependency: matplotlib
"""
LEVELS = ["Producers", "Primary consumers", "Secondary consumers", "Tertiary consumers"]

def read_nonnegative(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative value.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a number.")

def calculate(initial):
    available = [initial]
    for _ in range(3):
        available.append(available[-1] * 0.10)
    lost = [available[i] - available[i + 1] for i in range(3)] + [available[3] * 0.90]
    return available, lost

def main():
    print("=== Ecosystem Energy Flow (10% Rule) ===")
    forest_initial = read_nonnegative("Enter initial producer energy for forest (kJ): ")
    grassland_initial = read_nonnegative("Enter initial producer energy for grassland (kJ): ")

    results = {}
    for name, initial in [("Forest", forest_initial), ("Grassland", grassland_initial)]:
        available, lost = calculate(initial)
        results[name] = available
        print(f"\n{name.upper()} ECOSYSTEM")
        print(f"{'Trophic level':<25}{'Energy available (kJ)':>23}{'Energy lost (kJ)':>20}")
        print("-" * 68)
        for i, level in enumerate(LEVELS):
            print(f"{level:<25}{available[i]:>23.2f}{lost[i]:>20.2f}")
        print(f"Total energy at producer level: {initial:.2f} kJ")

    print("\nCOMPARISON")
    if forest_initial > grassland_initial:
        print("Forest has greater initial producer energy.")
    elif grassland_initial > forest_initial:
        print("Grassland has greater initial producer energy.")
    else:
        print("Both ecosystems have equal initial producer energy.")

    try:
        import matplotlib.pyplot as plt
        x = range(len(LEVELS))
        plt.figure(figsize=(9, 5))
        plt.plot(x, results["Forest"], marker="o", label="Forest")
        plt.plot(x, results["Grassland"], marker="s", label="Grassland")
        plt.xticks(list(x), LEVELS, rotation=15)
        plt.ylabel("Energy available (kJ)")
        plt.title("Energy Flow Across Trophic Levels")
        plt.legend()
        plt.tight_layout()
        plt.savefig("assignment2_energy_flow.png")
        print("Graph saved as assignment2_energy_flow.png")
        plt.show()
    except ImportError:
        print("Graph skipped: install matplotlib using 'pip install matplotlib'.")

if __name__ == "__main__":
    main()
