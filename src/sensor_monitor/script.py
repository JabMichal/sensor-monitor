from sensor_monitor.csv_reader import read_measurements
from sensor_monitor.analyzer import analyze_measurements
try:
    data = analyze_measurements(read_measurements("../../data/measurements.csv"))
    print(data)
except FileNotFoundError:
    print("File doesn't exist")
except ValueError:
    print("Wrong value in measurements.csv")
except KeyError:
    print("Missing column in measurement.csv")
finally:
    print("THE END")
    
    