def analyze_measurements(
    measurements: list[dict[str, int | float]]
    ) -> dict[str, int | float | bool]:
    threshold = 27.0
    if not measurements:
        raise ValueError("List is empty")
            
    temperatures = []
    for measurement in measurements:
        temperatures.append(measurement["temperature"])
    average_temperature = sum(temperatures)/len(temperatures)
    min_temperature = min(temperatures)
    max_temperature = max(temperatures)
    threshold_exceeded = max_temperature > threshold
    return {"average_temperature": average_temperature,
            "min_temperature": min_temperature,
            "max_temperature": max_temperature,
            "threshold_exceeded": threshold_exceeded}
    
            
        