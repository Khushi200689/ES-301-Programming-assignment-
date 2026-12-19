"""
ES-301 | Assignment 4
Environmental Pollution Monitoring and Analysis
Run: python assignment4_pollution_monitoring.py
Optional graph dependency: matplotlib
AQI categories follow commonly used Indian AQI bands.
"""
def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Enter a number.")

def aqi_category(aqi):
    if aqi < 0:
        return "Invalid AQI"
    if aqi <= 50: return "Good"
    if aqi <= 100: return "Satisfactory"
    if aqi <= 200: return "Moderately polluted"
    if aqi <= 300: return "Poor"
    if aqi <= 400: return "Very poor"
    return "Severe"

def main():
    print("=== Environmental Pollution Monitoring and Analysis ===")
    aqi = read_float("Enter Air Quality Index (AQI): ")
    ph = read_float("Enter water pH: ")
    turbidity = read_float("Enter water turbidity (NTU): ")
    dissolved_oxygen = read_float("Enter dissolved oxygen (mg/L): ")
    noise = read_float("Enter recorded noise level (dB): ")
    noise_limit = read_float("Enter permissible noise limit (dB): ")

    print("\nPOLLUTION REPORT")
    print(f"AQI: {aqi:.2f} - {aqi_category(aqi)}")
    ph_ok = 6.5 <= ph <= 8.5
    print(f"Water pH: {ph:.2f} - {'Within' if ph_ok else 'Outside'} normal range (6.5-8.5)")
    print(f"Turbidity: {turbidity:.2f} NTU")
    print(f"Dissolved oxygen: {dissolved_oxygen:.2f} mg/L")
    print(f"Noise: {noise:.2f} dB - {'Within' if noise <= noise_limit else 'Above'} user-defined limit ({noise_limit:.2f} dB)")

    # A transparent comparison score is used to identify the highest concern.
    # AQI is already an index; other measurements are compared with stated reference values.
    scores = {
        "Air (AQI)": max(aqi, 0),
        "Water pH deviation": abs(ph - 7.5) * 20,
        "Water turbidity": max(turbidity, 0),
        "Low dissolved oxygen concern": max(0, 5 - dissolved_oxygen) * 20,
        "Noise above limit": max(0, noise - noise_limit) * 10,
    }
    most_concerning = max(scores, key=scores.get)
    print(f"\nHighest concern by screening score: {most_concerning}")
    print("Screening scores (for comparison only):")
    for name, score in scores.items():
        print(f"- {name}: {score:.2f}")

    print("\nPREVENTION AND CONTROL MEASURES")
    if aqi > 100:
        print("- Reduce vehicle emissions, avoid open waste burning and control industrial emissions.")
    if not ph_ok or turbidity > 5 or dissolved_oxygen < 5:
        print("- Treat wastewater, prevent chemical discharge and monitor water quality regularly.")
    if noise > noise_limit:
        print("- Use silencers, maintain equipment and restrict unnecessary honking/loudspeakers.")
    if aqi <= 100 and ph_ok and turbidity <= 5 and dissolved_oxygen >= 5 and noise <= noise_limit:
        print("- Continue regular monitoring and maintain pollution-prevention practices.")

    try:
        import matplotlib.pyplot as plt
        labels = ["AQI", "Turbidity", "DO concern", "Noise excess"]
        values = [max(aqi, 0), max(turbidity, 0), max(0, 5-dissolved_oxygen), max(0, noise-noise_limit)]
        plt.figure(figsize=(8, 5))
        plt.bar(labels, values)
        plt.title("Environmental Parameter Screening Comparison")
        plt.ylabel("Recorded / derived value (different units)")
        plt.tight_layout()
        plt.savefig("assignment4_pollution_chart.png")
        print("Graph saved as assignment4_pollution_chart.png")
        plt.show()
    except ImportError:
        print("Graph skipped: install matplotlib using 'pip install matplotlib'.")
    print("\nNote: The comparison chart uses different units and is a screening aid, not a scientific combined pollution index.")

if __name__ == "__main__":
    main()
