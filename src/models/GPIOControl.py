from src.logger import logger
from src.models.base import GPIOController
from typing import Dict, Any 

class RPiGPIODevice(GPIOController):
    def initialize(self, config: Dict[str, Any]):
        try:
            import RPi.GPIO as GPIO
            self.gpio_lib = GPIO

            mode_mapping = {
                "BCM": GPIO.BCM,
                "BOARD": GPIO.BOARD
            }
            mode = mode_mapping.get(config.get("mode", "BCM"))
            if not mode:
                raise ValueError(f"Unsupported GPIO mode: {config.get('mode')}")
            self.gpio_lib.setmode(mode)

            self.pins = config.get("pins", [])
            for pin_config in self.pins:
                pin = pin_config['pin']
                initial_state = GPIO.HIGH if pin_config.get('initial_state', False) else GPIO.LOW
                self.gpio_lib.setup(pin, GPIO.OUT)
                self.gpio_lib.output(pin, initial_state)  # Set initial state
            return self
        except Exception as e:
            logger.error(f"RPi.GPIO init error: {str(e)}", exc_info=True)
            raise

    def read(self, pin):
        try:
            return self.gpio_lib.input(pin)
        except Exception as e:
            logger.error(f"RPi GPIO read error: {str(e)}")
            return None

    def write(self, pin, state):
        try:
            self.gpio_lib.output(pin, self.gpio_lib.HIGH if state else self.gpio_lib.LOW)
            return True
        except Exception as e:
            logger.error(f"RPi GPIO write error: {str(e)}")
            return False

    def cleanup(self):
        if self.gpio_lib:
            self.gpio_lib.cleanup()

class RockPiGPIODevice(GPIOController):
    def __init__(self):
        self.gpio_lib = None
        
    def initialize(self, config):
        try:
            from pyRock.gpio import gpio
            self.gpio_lib = gpio
            self.gpio_lib.setup(config['pins'])
            logger.info("RockPi GPIO initialized")
        except ImportError as e:
            logger.error("pyRock.gpio not available")
            raise

    def read(self, pin):
        try:
            return self.gpio_lib.input(pin)
        except Exception as e:
            logger.error(f"RockPi GPIO read error: {str(e)}")
            return None

    def write(self, pin, state):
        try:
            self.gpio_lib.output(pin, state)
            return True
        except Exception as e:
            logger.error(f"RockPi GPIO write error: {str(e)}")
            return False

    def cleanup(self):
        if self.gpio_lib:
            self.gpio_lib.cleanup()