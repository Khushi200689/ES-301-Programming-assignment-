"""
ES-301 | Assignment 5
Rainwater Harvesting and Water Conservation Calculator
Run: python assignment5_rainwater_harvesting.py
"""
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

def main():
    print("=== Rainwater Harvesting and Water Conservation Calculator ===")
    area = read_nonnegative("Enter rooftop area (m^2): ")
    rainfall = read_nonnegative("Enter annual rainfall (mm): ")
    while True:
        efficiency = read_nonnegative("Enter collection efficiency (decimal, 0 to 1): ")
        if efficiency <= 1:
            break
        print("Efficiency must be between 0 and 1.")
    while True:
        people = read_nonnegative("Enter number of people: ")
        if people.is_integer():
            people = int(people)
            break
        print("Number of people must be a whole number.")
    daily_use = read_nonnegative("Enter daily water consumption per person (litres): ")

    harvested_m3 = area * rainfall * efficiency / 1000
    annual_demand_litres = people * daily_use * 365
    annual_demand_m3 = annual_demand_litres / 1000
    demand_met = (harvested_m3 / annual_demand_m3 * 100) if annual_demand_m3 else 0

    print("\nRAINWATER HARVESTING REPORT")
    print(f"Potential rainwater harvested: {harvested_m3:.2f} m^3 ({harvested_m3*1000:.2f} litres)")
    print(f"Annual water demand: {annual_demand_m3:.2f} m^3 ({annual_demand_litres:.2f} litres)")
    print(f"Demand fulfilled by harvesting: {min(demand_met, 100):.2f}%")
    if harvested_m3 >= annual_demand_m3:
        print("The estimated harvested rainwater can meet the calculated annual demand.")
    else:
        print(f"Estimated shortfall: {annual_demand_m3 - harvested_m3:.2f} m^3 per year.")

    print("\nWATER CONSERVATION MEASURES")
    print("- Install rooftop gutters, filters and a properly sized storage tank.")
    print("- Recharge groundwater through suitable recharge pits where soil and local rules permit.")
    print("- Repair leaks and use water-efficient fixtures.")
    print("- Reuse suitable greywater for gardening and cleaning.")
    print("\nConclusion: Rainwater harvesting can reduce dependence on conventional water supplies.")

if __name__ == "__main__":
    main()
