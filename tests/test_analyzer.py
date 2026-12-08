import pytest
from sensor_monitor.analyzer import analyze_measurements

@pytest.mark.parametrize(
    "measurements, expected",
    [
        ([  {"temperature": 1, "voltage": 2.9},
            {"temperature": 2, "voltage": 3.5},
            {"temperature": 3, "voltage": 4.1}], 
         {  "average_temperature": 2,
            "min_temperature": 1,
            "max_temperature": 3,
            "temperature_threshold_exceed": False,
            "average_voltage": 3.5,
            "min_voltage": 2.9,
            "max_voltage": 4.1,
            "voltage_threshold_exceed": True}),
        ([  {"temperature": 20, "voltage": 3.1},
            {"temperature": 30, "voltage": 3.3},
            {"temperature": 10, "voltage": 3.5}], 
         {  "average_temperature": 20,
            "min_temperature": 10,
            "max_temperature": 30,
            "temperature_threshold_exceed": True,
            "average_voltage": 3.3,
            "min_voltage": 3.1,
            "max_voltage": 3.5,
            "voltage_threshold_exceed": False}),
        ([  {"temperature": 10, "voltage": 3.1},
            {"temperature": 0, "voltage": 3.3},
            {"temperature": -10, "voltage": 3.8}], 
         {  "average_temperature": 0,
            "min_temperature": -10,
            "max_temperature": 10,
            "temperature_threshold_exceed": False,
            "average_voltage": 3.4,
            "min_voltage": 3.1,
            "max_voltage": 3.8,
            "voltage_threshold_exceed": True}),
        ([  {"temperature": 2.9, "voltage": 2.8},
            {"temperature": 27.1, "voltage": 3.3},
            {"temperature": 10, "voltage": 3.5},
            {"temperature": 0, "voltage": 3.4}], 
         {  "average_temperature": 10,
            "min_temperature": 0,
            "max_temperature": 27.1,
            "temperature_threshold_exceed": True,
            "average_voltage": 3.25,
            "min_voltage": 2.8,
            "max_voltage": 3.5,
            "voltage_threshold_exceed": True})
    ]
)

def test_analyze_measurements(measurements, expected):    
    result = analyze_measurements(measurements)
    assert result ==  pytest.approx(expected)

def test_analyze_measurements_empty_list():
    empty_list = []    
    with pytest.raises(ValueError):
        analyze_measurements(empty_list)
        
def test_analyze_measurements_temperature_under_limit():
    measurements = [  {"temperature": 20, "voltage": 3.1},
        {"temperature": 30, "voltage": 3.3},
        {"temperature": 10, "voltage": 3.5}] 
    expected = {  "average_temperature": 20,
        "min_temperature": 10,
        "max_temperature": 30,
        "temperature_threshold_exceed": False,
        "average_voltage": 3.3,
        "min_voltage": 3.1,
        "max_voltage": 3.5,
        "voltage_threshold_exceed": False}
    result = analyze_measurements(measurements, temperature_threshold = 35)
    assert result == pytest.approx(expected)
    
def test_analyze_measurements_wrong_voltage_limits():
    measurements = [  {"temperature": 20, "voltage": 3.1},
        {"temperature": 30, "voltage": 3.3},
        {"temperature": 10, "voltage": 3.5}]        
    with pytest.raises(ValueError):
        analyze_measurements(measurements, 
            voltage_lower_threshold= 4.0, 
            voltage_upper_threshold= 3.0)
        
def test_analyze_measurements_missing_key():
    measurements = [  {"temperature": 20, "wrong_key": 3.1},
        {"temperature": 30, "voltage": 3.3},
        {"temperature": 10, "voltage": 3.5}] 
    with pytest.raises(ValueError):
        analyze_measurements(measurements)
        
def test_analyze_measurements_wrong_value_type():
    measurements = [  {"temperature": 20, "voltage": "high"},
        {"temperature": 30, "voltage": 3.3},
        {"temperature": 10, "voltage": 3.5}] 
    with pytest.raises(TypeError):
        analyze_measurements(measurements)
        
        