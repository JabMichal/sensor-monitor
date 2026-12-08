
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
            
    
    temperatures = []
    voltages = []
    for measurement in measurements:
        try:
            validated_measurements = create_measurement(
                measurement["temperature"],
                measurement["voltage"])
            temperatures.append(validated_measurements["temperature"])
            voltages.append(validated_measurements["voltage"])
        except KeyError:
            raise ValueError("Missing measurement key")
    average_temperature = sum(temperatures)/len(temperatures)
    min_temperature = min(temperatures)
    max_temperature = max(temperatures)
    average_voltage = sum(voltages)/len(voltages)
    min_voltage = min(voltages)
    max_voltage = max(voltages)
    voltage_threshold_exceed = max_voltage > voltage_upper_threshold or min_voltage < voltage_lower_threshold    
    temperature_threshold_exceed = max_temperature > temperature_threshold
    return {"average_temperature": average_temperature,
            "min_temperature": min_temperature,
            "max_temperature": max_temperature,
            "temperature_threshold_exceed": temperature_threshold_exceed,
            "average_voltage": average_voltage, 
            "min_voltage": min_voltage,
            "max_voltage": max_voltage,
            "voltage_threshold_exceed": voltage_threshold_exceed}
    
            
        