
from sensor_monitor.measurements import create_measurement

def analyze_measurements(
    measurements: list[dict[str, int | float]], 
    temperature_threshold: int | float = 27.0,
    voltage_lower_threshold: int | float = 3.0,
    voltage_upper_threshold: int | float = 3.6 
    ) -> dict[str, int | float | bool]:
    
    if not measurements:
        raise ValueError("List is empty")
    
    if voltage_lower_threshold >= voltage_upper_threshold:
        raise ValueError("Voltage lower threshold is higher or equal upper threshold")
            
    validated_measurements = validate_measurements(measurements)
    statistics = calculate_statistics(validated_measurements)
    threshold_results = check_thresholds(statistics, temperature_threshold,
                            voltage_lower_threshold, voltage_upper_threshold)

    return {**statistics, **threshold_results}
    
def validate_measurements(measurements: list[dict[str, int | float]]) -> list[dict[str, int | float]]:    
    validated_measurements = []
    for measurement in measurements:        
        try:
            validated_measurements.append(create_measurement(
                measurement["temperature"],
                measurement["voltage"]))
        except KeyError:
            raise ValueError("Missing measurement key")
    return validated_measurements

def calculate_statistics(validated_measurements: list[dict[str, int | float]]
    ) -> dict[str, int | float]:
    temperatures = [] 
    voltages = []
    for measurement in validated_measurements:
        temperatures.append(measurement["temperature"])
        voltages.append(measurement["voltage"])
    average_temperature = sum(temperatures)/len(temperatures)
    min_temperature = min(temperatures)
    max_temperature = max(temperatures)
    average_voltage = sum(voltages)/len(voltages)
    min_voltage = min(voltages)
    max_voltage = max(voltages)
    return {"average_temperature": average_temperature,
            "min_temperature": min_temperature,
            "max_temperature": max_temperature,
            "average_voltage": average_voltage, 
            "min_voltage": min_voltage,
            "max_voltage": max_voltage}

def check_thresholds(
    statistics: dict[str, int | float],
    temperature_threshold: int | float,
    voltage_lower_threshold: int | float,
    voltage_upper_threshold: int | float
    ) -> dict[str, bool]:
    voltage_threshold_exceed = statistics["max_voltage"] > voltage_upper_threshold  or statistics["min_voltage"]  < voltage_lower_threshold
    temperature_threshold_exceed = statistics["max_temperature"] > temperature_threshold
    return {"temperature_threshold_exceed": temperature_threshold_exceed,
            "voltage_threshold_exceed": voltage_threshold_exceed}    
