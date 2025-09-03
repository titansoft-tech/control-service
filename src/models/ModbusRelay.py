# src/modes/ModbusRelay.py
import socket
import time
from typing import Dict, Any, List, Optional
from src.models.base import ModbusController
from pymodbus.client import ModbusTcpClient
from src.logger import logger

def _send_initialization_command(config: Dict[str, Any]) -> bool:
    """Helper to send a raw initialization command via socket."""
    if 'init_command' not in config:
        logger.info('init_command not provided, skipping initialization.')
        return True

    try:
        cmd_str = config['init_command']
        init_command = [int(byte.strip(), 16) for byte in cmd_str.split(',')]

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(config.get('RECV_TIMEOUT', 5))
            sock.connect((config['host'], config.get('port', 502)))
            sock.send(bytes(init_command))
            time.sleep(config.get('DELAY', 0.2))
            response = sock.recv(1024)
            logger.debug(f"Initialization response: {response.hex()}")
            return True
    except Exception as e:
        logger.error(f"Initialization failed: {str(e)}")
        return False

class WaveshareModbusRelay(ModbusController):
    def __init__(self):
        self.client = None
        self.config = None
        
    def connect(self, config):
        """Handle connection using pymodbus"""
        try:
            self.config = config
            self.client = ModbusTcpClient(
                config['host'],
                port=config.get('port', 502),
                timeout=config.get('RECV_TIMEOUT', 5)
            )
            return self.client.connect()
        except Exception as e:
            logger.error(f"Modbus connection error: {str(e)}")
            return False

    def initialize(self, config) -> bool:
        """Device-specific initialization using the helper."""
        self.config = config
        return _send_initialization_command(self.config)

    def send_command(self, command):
        try:
            result = self.client.write_coil(
                command['address'],
                command['value'],
                unit=command.get('unit_id', 1)
            )
            return not result.isError()
        except Exception as e:
            logger.error(f"Modbus command error: {str(e)}")
            return False

    def read_state(self, address):
        try:
            result = self.client.read_coils(address, 1)
            return result.bits[0]
        except Exception as e:
            logger.error(f"Modbus read error: {str(e)}")
            return None

    def read_single_digital_input(self, address: int, unit_id: int = 1) -> Optional[bool]:
        """Read the state of a single digital input at the specified address."""
        try:
            result = self.client.read_discrete_inputs(
                address,
                1,
                unit=unit_id
            )
            if result.isError():
                logger.error(f"Error reading digital input at address {address}")
                return None
            return result.bits[0]
        except Exception as e:
            logger.error(f"Modbus read error for digital input at address {address}: {str(e)}")
            return None

    def read_multiple_digital_inputs(self, start_address: int, count: int, unit_id: int = 1) -> Optional[List[bool]]:
        """Read the state of multiple digital inputs starting from start_address"""
        try:
            result = self.client.read_discrete_inputs(
                start_address,
                count,
                unit=unit_id
            )
            if result.isError():
                logger.error(f"Error reading {count} digital inputs from address {start_address}")
                return None
            return result.bits[:count]
        except Exception as e:
            logger.error(f"Modbus read error for multiple digital inputs: {str(e)}")
            return None

    def disconnect(self):
        if self.client:
            self.client.close()