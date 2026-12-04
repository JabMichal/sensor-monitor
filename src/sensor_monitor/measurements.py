def create_measurement(temperature: int | float, voltage: int | float) -> dict[str, int | float]:
    """Creates a measurement dictionary."""
    if not isinstance(temperature, (int, float)):
        raise TypeError("Wrong temperature type")
    elif not isinstance(voltage, (int, float)):
        raise TypeError("Wrong voltage type")
    return {"temperature": temperature, "voltage": voltage}

