import pytest
from sensor_monitor.analyzer import analyze_measurements

@pytest.mark.parametrize(
    "measurements, expected",
    [
        ([  {"temperature": 1, "voltage": 3.3},
            {"temperature": 2, "voltage": 3.3},
            {"temperature": 3, "voltage": 3.3}], 
         {  "average_temperature": 2,
            "min_temperature": 1,
            "max_temperature": 3,
            "threshold_exceeded": False}),
        ([  {"temperature": 20, "voltage": 3.3},
            {"temperature": 30, "voltage": 3.3},
            {"temperature": 10, "voltage": 3.3}], 
         {  "average_temperature": 20,
            "min_temperature": 10,
            "max_temperature": 30,
            "threshold_exceeded": True}),
        ([  {"temperature": 10, "voltage": 3.3},
            {"temperature": 0, "voltage": 3.3},
            {"temperature": -10, "voltage": 3.3}], 
         {  "average_temperature": 0,
            "min_temperature": -10,
            "max_temperature": 10,
            "threshold_exceeded": False}),
        ([  {"temperature": 2.9, "voltage": 3.3},
            {"temperature": 27.1, "voltage": 3.3},
            {"temperature": 10, "voltage": 3.3},
            {"temperature": 0, "voltage": 3.3}], 
         {  "average_temperature": 10,
            "min_temperature": 0,
            "max_temperature": 27.1,
            "threshold_exceeded": True})
    ]
)

def test_analyze_measurements(measurements, expected):    
    result = analyze_measurements(measurements)
    assert result == expected

def test_analyze_measurements_empty_list():
    empty_list = []    
    with pytest.raises(ValueError):
        analyze_measurements(empty_list)
        
        