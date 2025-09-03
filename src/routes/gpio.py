from fastapi import APIRouter, HTTPException, Query
from src.state import device_registry
from src.logger import logger
import asyncio

router = APIRouter(prefix="/control/gpio", tags=["GPIO"])

@router.post("/{device_name}/{pin}")
async def control_gpio(device_name: str, pin: int, state: bool):
    """Set a GPIO pin state."""
    logger.info(f"Controlling GPIO device: {device_name} pin {pin}")
    device = device_registry.get_gpio(device_name)
    if not device:
        logger.warning(f"GPIO device {device_name} not found")
        raise HTTPException(status_code=404, detail="GPIO device not found")

    success = device.write(pin, state)
    return {"status": "success" if success else "failed"}

@router.get("/{device_name}/{pin}")
async def read_gpio(device_name: str, pin: int):
    """Read a GPIO pin state."""
    device = device_registry.get_gpio(device_name)
    if not device:
        raise HTTPException(status_code=404, detail="GPIO device not found")
    state = device.read(pin)
    return {"state": state}

@router.post("/{device_name}/{pin}/pulse")
async def pulse_gpio(
    device_name: str,
    pin: int,
    desired_state: bool,
    duration: float = Query(..., gt=0, description="Seconds to keep the pin in the desired state")
):
    """Set a GPIO pin to *desired_state* for *duration* seconds, then set it to the *opposite* state.

    Unlike the previous implementation that restored the *original* state, this function
    explicitly toggles the pin to the logical NOT of *desired_state* after the delay.
    """
    logger.info(
        f"Pulsing GPIO {device_name} pin {pin}: desired_state={desired_state} duration={duration}s"
    )

    device = device_registry.get_gpio(device_name)
    if not device:
        raise HTTPException(status_code=404, detail="GPIO device not found")

    # Set to desired state
    if not device.write(pin, desired_state):
        logger.error(f"Failed to set GPIO {device_name} pin {pin} to {desired_state}")
        raise HTTPException(status_code=500, detail="Failed to set pin state")

    # Hold for the specified duration
    await asyncio.sleep(duration)

    # Toggle to the opposite state
    opposite_state = not desired_state
    if not device.write(pin, opposite_state):
        logger.error(
            f"Failed to set GPIO {device_name} pin {pin} to opposite state {opposite_state}"
        )
        raise HTTPException(status_code=500, detail="Failed to toggle pin state")

    return {"status": "success"} 