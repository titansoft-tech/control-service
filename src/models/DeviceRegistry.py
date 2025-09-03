from typing import Dict, Any
from src.models.base import GPIOController, ModbusController
from src.logger import logger

class DeviceRegistry:
    def __init__(self):
        self.gpio_devices: Dict[str, GPIOController] = {}
        self.modbus_devices: Dict[str, ModbusController] = {}
        
    def register_gpio(self, name: str, device: GPIOController):
        """Упрощенная регистрация, т.к. инициализация уже выполнена в фабрике"""
        logger.info(f"Registering GPIO device: {name}")
        self.gpio_devices[name] = device
        
    def register_modbus(self, name: str, device: ModbusController):
        """Аналогично для Modbus"""
        logger.info(f"Registering Modbus device: {name}")
        self.modbus_devices[name] = device
            
    def get_gpio(self, name: str) -> GPIOController:
        logger.debug(f"Get GPIO devices: {self.gpio_devices.get(name)}")
        return self.gpio_devices.get(name)
    
    def get_modbus(self, name: str) -> ModbusController:
        return self.modbus_devices.get(name)
    
    def cleanup(self):
        logger.info("Cleaning up GPIO devices")
        for device in self.gpio_devices.values():
            device.cleanup()
            
        logger.info("Disconnecting Modbus devices")
        for device in self.modbus_devices.values():
            device.disconnect()

__all__ = ['DeviceRegistry']