import pytest
from sensor_monitor.measurements import create_measurement



@pytest.mark.parametrize(
    "temperature, voltage",
    [
        (25.6, 3.3),
        (-10.5, 3.3),
        (0.0, 0.0)
    ]
)

def test_create_measurement(temperature, voltage):    
    result = create_measurement(temperature, voltage)
    assert result == {"temperature": temperature, "voltage": voltage}

def test_create_measurement_invalid_temperature():
    with pytest.raises(TypeError):
        create_measurement("hot", 3.3)
        
def test_create_measurement_invalid_voltage():
    with pytest.raises(TypeError):
        create_measurement(12.2, "high")
        
        