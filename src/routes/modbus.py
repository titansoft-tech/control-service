from typing import Dict, Any
from fastapi import APIRouter, HTTPException
from src.state import device_registry
from src.logger import logger

router = APIRouter(prefix="/control/modbus", tags=["Modbus"])

@router.post("/{device_name}")
async def control_modbus(device_name: str, command: Dict[str, Any]):
    """Send a command to a Modbus device."""
    logger.info(f"Sending command to Modbus device: {device_name}")
    device = device_registry.get_modbus(device_name)
    if not device:
        raise HTTPException(status_code=404, detail="Modbus device not found")
    success = device.send_command(command)
    return {"status": "success" if success else "failed"}

@router.get("/{device_name}/{address}")
async def read_modbus(device_name: str, address: int):
    """Read a register/address from a Modbus device."""
    device = device_registry.get_modbus(device_name)
    if not device:
        raise HTTPException(status_code=404, detail="Modbus device not found")
    state = device.read_state(address)
    return {"state": state}

@router.get("/{device_name}/digital_input/{address}")
async def read_modbus_digital_input(device_name: str, address: int, unit_id: int = 1):
    """Read a single digital input from a Modbus device."""
    logger.debug(f"Reading single digital input from {device_name} at address {address}")
    device = device_registry.get_modbus(device_name)
    if not device:
        raise HTTPException(status_code=404, detail="Modbus device not found")
    
    if not hasattr(device, "read_single_digital_input"):
        raise HTTPException(status_code=400, detail=f"Device {device_name} does not support reading digital inputs.")

    state = device.read_single_digital_input(address, unit_id)
    if state is None:
        raise HTTPException(status_code=500, detail="Failed to read digital input")
        
    return {"address": address, "state": state}

@router.get("/{device_name}/digital_inputs/")
async def read_modbus_multiple_digital_inputs(device_name: str, start_address: int, count: int, unit_id: int = 1):
    """Read multiple digital inputs from a Modbus device."""
    logger.info(f"Reading {count} digital inputs from {device_name} starting at address {start_address}")
    device = device_registry.get_modbus(device_name)
    if not device:
        raise HTTPException(status_code=404, detail="Modbus device not found")
        
    if not hasattr(device, "read_multiple_digital_inputs"):
        raise HTTPException(status_code=400, detail=f"Device {device_name} does not support reading multiple digital inputs.")

    states = device.read_multiple_digital_inputs(start_address, count, unit_id)
    if states is None:
        raise HTTPException(status_code=500, detail="Failed to read multiple digital inputs")
        
    return {"start_address": start_address, "count": count, "states": states} 