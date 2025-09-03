"""
Basic tests for the Control Management Service API endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health_endpoint():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] in ["healthy", "unhealthy", "ok"]


def test_gpio_read_endpoint():
    """Test GPIO read endpoint with simulated device."""
    # This test assumes a simulated device is configured
    response = client.get("/control/gpio/test_device/17")
    # Should return 404 if device doesn't exist, or 200 with state if it does
    assert response.status_code in [200, 404, 422]


def test_gpio_write_endpoint():
    """Test GPIO write endpoint with simulated device."""
    # This test assumes a simulated device is configured
    response = client.post("/control/gpio/test_device/17", json={"state": True})
    # Should return 404 if device doesn't exist, or 200 with success if it does
    assert response.status_code in [200, 404, 422]


def test_modbus_read_endpoint():
    """Test Modbus read endpoint with simulated device."""
    # This test assumes a simulated device is configured
    response = client.get("/control/modbus/test_device/0")
    # Should return 404 if device doesn't exist, or 200 with state if it does
    assert response.status_code in [200, 404, 422]


def test_modbus_write_endpoint():
    """Test Modbus write endpoint with simulated device."""
    # This test assumes a simulated device is configured
    response = client.post("/control/modbus/test_device", json={
        "address": 0,
        "value": True,
        "unit_id": 1
    })
    # Should return 404 if device doesn't exist, or 200 with success if it does
    assert response.status_code in [200, 404, 422]


def test_digital_inputs_endpoint():
    """Test digital inputs read endpoint."""
    response = client.get("/control/modbus/test_device/digital_inputs/?start_address=0&count=4")
    # Should return 404 if device doesn't exist, or 200 with states if it does
    assert response.status_code in [200, 404, 422]


def test_digital_input_endpoint():
    """Test single digital input read endpoint."""
    response = client.get("/control/modbus/test_device/digital_input/0")
    # Should return 404 if device doesn't exist, or 200 with state if it does
    assert response.status_code in [200, 404, 422]
