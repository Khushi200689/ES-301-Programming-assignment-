"""
ES-301 | Assignment 3
Biodiversity Assessment and Conservation Analysis
Run: python assignment3_biodiversity_assessment.py
"""
VALID_CATEGORIES = {"common", "endangered", "endemic"}

def main():
    print("=== Biodiversity Assessment and Conservation Analysis ===")
    while True:
        try:
            count = int(input("Enter number of species records: "))
            if count <= 0:
                print("Enter at least one species.")
                continue
            break
        except ValueError:
            print("Enter a whole number.")

    records = []
    for i in range(count):
        print(f"\nSpecies record {i + 1}")
        name = input("Species name: ").strip()
        while not name:
            name = input("Name cannot be blank. Enter species name: ").strip()
        while True:
            try:
                population = int(input("Number of individuals: "))
                if population < 0:
                    print("Population cannot be negative.")
                    continue
                break
            except ValueError:
                print("Enter a whole number.")
        category = input("Category (common/endangered/endemic): ").strip().lower()
        while category not in VALID_CATEGORIES:
            category = input("Enter common, endangered or endemic: ").strip().lower()
        records.append({"name": name, "population": population, "category": category})

    total_population = sum(r["population"] for r in records)
    endangered_count = sum(1 for r in records if r["category"] == "endangered")
    endangered_percent = endangered_count / len(records) * 100

    print("\nBIODIVERSITY DATABASE")
    print(f"{'Species':<25}{'Population':>14}{'Category':>16}")
    print("-" * 55)
    for r in records:
        print(f"{r['name']:<25}{r['population']:>14}{r['category']:>16}")
    print(f"\nTotal species: {len(records)}")
    print(f"Total population: {total_population}")
    print(f"Endangered species: {endangered_count} ({endangered_percent:.2f}%)")

    lowest = min(r["population"] for r in records)
    print("Species with lowest population:")
    for r in records:
        if r["population"] == lowest:
            print(f"- {r['name']} ({r['population']} individuals)")

    print("\nCONSERVATION SUGGESTIONS")
    if endangered_count:
        print("- Protect habitats and prevent hunting or illegal trade of endangered species.")
        print("- Monitor endangered populations regularly and support breeding programmes.")
    if any(r["category"] == "endemic" for r in records):
        print("- Protect the local habitats of endemic species and prevent invasive species.")
    if any(r["category"] == "common" for r in records):
        print("- Maintain green spaces and reduce pollution to support common species.")
    if total_population == 0:
        print("- Conduct a field survey to verify the recorded populations.")

    print("\nConclusion: Biodiversity records help identify vulnerable species and plan conservation action.")

if __name__ == "__main__":
    main()
