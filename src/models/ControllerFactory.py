# src/models/ControllerFactory.py

from typing import Dict, Type, Any
from src.models.base import GPIOController, ModbusController
from src.logger import logger

class ControllerFactory:
    """
    Unified factory for creating controllers for both GPIO and Modbus devices.
    
    All controller classes (whether GPIO or Modbus) are registered here.
    When creating a controller, the factory will check:
      - If the instance has an 'initialize' method, it will call it (assumed for GPIO).
      - Otherwise, if the instance has a 'connect' method, it will use that (assumed for Modbus).
    """
    _controllers: Dict[str, Type[Any]] = {}

    @classmethod
    def register(cls, device_type: str, controller_class: Type[Any]) -> None:
        """
        Register a controller class with a device type.
        """
        cls._controllers[device_type] = controller_class
        logger.info(f"Registered controller: {device_type}")

    @classmethod
    def create(cls, device_type: str, config: Dict[str, Any]) -> Any:
        """
        Create and initialize a controller instance given its device type and configuration.
        
        For controllers implementing 'initialize' (GPIO), it calls that method.
        For controllers implementing 'connect' (Modbus), it calls connect and checks its result.
        """
        controller_class = cls._controllers.get(device_type)
        if not controller_class:
            available = ", ".join(cls._controllers.keys())
            raise ValueError(f"Unsupported controller: {device_type}. Available: {available}")
        
        instance = controller_class()
        logger.debug(f"Creating {device_type} controller")

        # First handle connection-oriented devices (Modbus)
        if hasattr(instance, "connect"):
            if not instance.connect(config):
                raise ConnectionError(f"Connection failed for {device_type}")
            # Perform post-connection initialization if exists
            if hasattr(instance, "initialize"):
                if not instance.initialize(config):
                    raise RuntimeError(f"Initialization failed for {device_type}")
            return instance

        # Then handle initialization-oriented devices (GPIO)
        if hasattr(instance, "initialize"):
            result = instance.initialize(config)
            return result if result is not None else instance

        raise ValueError(f"Unrecognized controller type: {device_type}")

# --- Registration Section ---
# Make sure these imports are correct and that the modules exist.
from src.models.GPIOControl import RPiGPIODevice, RockPiGPIODevice
from src.models.ModbusRelay import WaveshareModbusRelay

ControllerFactory.register("RPiGPIODevice", RPiGPIODevice)
ControllerFactory.register("RockPiGPIODevice", RockPiGPIODevice)
ControllerFactory.register("WaveshareModbusRelay", WaveshareModbusRelay)