from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from src.config import config
from src.logger import logger
from src.models.ControllerFactory import ControllerFactory
from src.state import device_registry
from src.routes import router as control_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for initializing devices and cleaning up resources.
    """
    # Centralized device initialization
    def initialize_devices(device_type: str, devices: list, register_function: callable):
        """
        Initialize devices and register them in the device registry.

        Args:
            device_type (str): Type of the device (e.g., "GPIO" or "Modbus").
            devices (list): List of device configurations.
            register_function (callable): Function to register devices in the registry.
        """
        for device in devices:
            try:
                logger.info(f"Initializing {device_type} device: {device.name}")  # Use dot notation
                controller = ControllerFactory.create(
                    device_type=device.type,  # Use dot notation
                    config=device.config  # Use dot notation
                )

                # Only register if initialization succeeded
                if controller is not None:
                    register_function(device.name, controller)
                    logger.info(f"{device_type} device {device.name} registered")
                else:
                    logger.error(f"{device.name} failed initialization")

            except Exception as e:
                logger.error(f"{device_type} device {device.name} init failed: {str(e)}", exc_info=True)  # Use dot notation

    # Initialize GPIO devices
    initialize_devices("GPIO", config.gpio_devices, device_registry.register_gpio)

    # Initialize Modbus devices
    initialize_devices("Modbus", config.modbus_devices, device_registry.register_modbus)

    yield

    # Cleanup resources
    device_registry.cleanup()

# Create FastAPI app with lifespan handler
app = FastAPI(lifespan=lifespan)
app.include_router(control_router)