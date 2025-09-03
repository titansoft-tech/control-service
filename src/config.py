import os
from pathlib import Path
from typing import List, Dict, Optional, Any
import yaml
from pydantic import BaseModel, ValidationError

# Configuration Models
class GPIODeviceConfig(BaseModel):
    name: str
    type: str
    config: Dict[str, Any]

class ModbusDeviceConfig(BaseModel):
    name: str
    type: str
    config: Dict[str, Any]

class LoggingConfig(BaseModel):
    level: str
    file: Optional[str] = None
    max_size_mb: int
    backup_count: int

class ServiceConfig(BaseModel):
    name: str
    env: str
    version: str

class AppConfig(BaseModel):
    service: ServiceConfig
    logging: LoggingConfig
    gpio_devices: List[GPIODeviceConfig] = []
    modbus_devices: List[ModbusDeviceConfig] = []

class Config:
    _instance = None

    def __init__(self):
        self.config = self._load_config()

    @classmethod
    def get_config(cls) -> AppConfig:
        """
        Returns a singleton instance of the application configuration.
        """
        if not cls._instance:
            cls._instance = cls()
        return cls._instance.config

    def _load_config(self) -> AppConfig:
        """
        Load configuration from a YAML file.
        """
        base_dir = Path(__file__).parent

        # Allow override through environment variable
        config_file_env = os.getenv("CONFIG_FILE")
        if config_file_env:
            config_path = Path(config_file_env)
            if not config_path.is_absolute():
                config_path = base_dir / config_path
        else:
            config_path = base_dir / "config.yaml"

        if not config_path.exists():
            raise FileNotFoundError(f"Config file not found: {config_path}")

        with open(config_path, "r") as f:
            raw_config = yaml.safe_load(f)

        try:
            return AppConfig(**raw_config)
        except ValidationError as e:
            raise ValueError(f"Configuration error: {e}")

# Shortcut for accessing configuration
config = Config.get_config()