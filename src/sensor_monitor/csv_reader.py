import csv

def read_measurements(file_path: str) -> list[dict[str, float]]:    
    """Reads temperature and voltage measurements from a CSV file."""
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        measurements = []
        for row in reader:
            measurements.append({
                "temperature": float(row['temperature']),
                "voltage": float(row['voltage'])})
        return measurements
            