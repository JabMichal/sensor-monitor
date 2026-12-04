import pytest
from sensor_monitor.csv_reader import read_measurements

expected = [{'temperature': 22.5, 'voltage': 3.3}, {'temperature': 25.0, 'voltage': 3.2}, {'temperature': 28.5, 'voltage': 3.3}, {'temperature': 24.0, 'voltage': 3.1}]

def test_read_measurements():
    result = read_measurements("data/measurements.csv")
    assert result == expected
    
def test_read_measurements_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_measurements("data/nonexistent.csv")
        
def test_read_measurements_missing_column():
    with pytest.raises(KeyError):
        read_measurements("tests/invalid_measurements.csv")
        
def test_read_measurements_invalid_value():
    with pytest.raises(ValueError):
        read_measurements("tests/invalid_value.csv")
        
        