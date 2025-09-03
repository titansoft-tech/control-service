#src/models/base.py
from abc import ABC, abstractmethod
from typing import Any, Dict, List

class GPIOController(ABC):
    @abstractmethod
    def initialize(self, config: Dict[str, Any]):
        """Initialize GPIO controller with configuration"""
        pass
    
    @abstractmethod
    def read(self, pin: int) -> bool:
        """Read state from GPIO pin"""
        pass
    
    @abstractmethod
    def write(self, pin: int, state: bool) -> bool:
        """Write state to GPIO pin"""
        pass
    
    @abstractmethod
    def cleanup(self):
        """Cleanup GPIO resources"""
        pass

class ModbusController(ABC):
    @abstractmethod
    def connect(self, config: Dict[str, Any]) -> bool:
        """Connect to Modbus device"""
        pass
    
    @abstractmethod
    def initialize(self, init_command: List[int]) -> bool:
        """Send initialization command to the device"""
        pass

    @abstractmethod
    def send_command(self, command: Dict[str, Any]) -> bool:
        """Send Modbus command"""
        pass
    
    @abstractmethod
    def read_state(self, address: int) -> Any:
        """Read state from Modbus device"""
        pass
    
    @abstractmethod
    def disconnect(self):
        """Disconnect from Modbus device"""
        pass