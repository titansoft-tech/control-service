# Control Management Service

A REST API built with FastAPI for managing peripheral devices through GPIO and Modbus interfaces. Provides unified control of heterogeneous hardware devices with secure API endpoints. Dockerized for easy deployment in industrial automation and IoT environments.

---

## Key Features

- **Multi-Protocol Support:** Control devices via GPIO (Raspberry Pi/Rock Pi) and Modbus TCP protocols
- **Device Registry:** Central management of registered GPIO and Modbus devices
- **Hardware Abstraction:** Unified interface for different device types and manufacturers
- **Safety Management:** Clean resource initialization and shutdown sequences
- **Structured Logging:** Detailed operation logging with configurable levels
- **Dockerized Deployment:** Container-based deployment with Docker Compose
- **Modbus Command Validation:** Safe command execution with parameter validation
- **GPIO State Management:** Atomic read/write operations with pin validation

---

## API Endpoints

### `POST /control/gpio/{device_name}/{pin}`
- **Description:** Set GPIO pin state on specified device
- **Parameters:**
  - `device_name` (string): Registered GPIO device name
  - `pin` (integer): Target pin number/identifier
  - Request Body: `{"state": boolean}`
- **Response Example:**
  ```json
  {
    "status": "success"
  }

### `GET /control/gpio/{device_name}/{pin}`
- **Description:** Read current state of GPIO pin
- **Response Example:**
  ```json
  {
    "state": true
  }

### `POST /control/modbus/{device_name}`
- **Description:** Send Modbus command to device
- **Request Body:** Modbus command parameters including address, value, and optional unit_id.
- **Request Body Example:**
  ```json
  {
    "address":0, 
    "value":true,
    "unit_id":1
  }
- **Response Example:**
  ```json
  {
    "status": "success"
  }

### `GET /control/modbus/{device_name}/{address}`
- **Description:** Read Modbus register state
- **Response Example:**
  ```json
  {
    "state": 255
  }

### `GET /control/modbus/{device_name}/digital_input/{address}`
- **Description:** Read the state of a single digital input on a Modbus device. **Note:** The `address` is 0-indexed, while physical board pins often start from 1.
- **Parameters:**
  - `device_name` (string): Registered Modbus device name.
  - `address` (integer): The 0-indexed address of the digital input.
  - `unit_id` (integer, optional): The Modbus unit ID (defaults to 1).
- **Response Example:**
  ```json
  {
    "address": 0,
    "state": true
  }

### `GET /control/modbus/{device_name}/digital_inputs/`
- **Description:** Read the state of multiple consecutive digital inputs on a Modbus device.
- **Query Parameters:**
  - `start_address` (integer): The 0-indexed starting address for the read.
  - `count` (integer): The number of digital inputs to read.
  - `unit_id` (integer, optional): The Modbus unit ID (defaults to 1).
- **Response Example:**
  ```json
  {
    "start_address": 0,
    "count": 4,
    "states": [true, false, true, false]
  }

### Health Check
- **Endpoint:** `GET /health`
- **Response Example:**
  ```json
  {
    "status": "healthy",
    "devices_connected": 4
  }

---

## How It Works

### Device Lifecycle Management
The service uses FastAPI's lifespan events for safe hardware interaction:

**Device Initialization:**
1. Loads device configurations from YAML
2. Initializes GPIO controllers (RPi/RockPi) and Modbus connections
3. Registers devices in central registry with validation

**Operation Safety:**
- Pin/register validation before operations
- Connection pooling for Modbus devices
- Atomic write operations with state verification

**Shutdown Sequence:**
1. Flush pending operations
2. Release GPIO resources
3. Close Modbus connections
4. Clear device registry

---

Here's the revised Project Structure section matching your actual directory tree:

```markdown
## Project Structure

```
control-service/
├── Dockerfile
├── requirements.txt
├── logs/                  # Auto-generated log files
└── src/
    │   config.py          # Configuration loader
    │   config.yaml        # Device definitions and service settings
    │   logger.py          # Logging configuration
    │   main.py            # FastAPI app and endpoints
    └── models/
        │   base.py             # Base classes for device interfaces
        │   DeviceRegistry.py   # Central device management
        │   GPIOControl.py      # GPIO controller implementations
        │   ModbusRelay.py      # Modbus protocol handler
└── tests/
        test_main.py       # API endpoint tests
```

Key implementation details:
- **GPIOControl.py**: Combines RPi/RockPi implementations with hardware abstraction
- **ModbusRelay.py**: Handles both TCP and RTU Modbus communication
- **DeviceRegistry.py**: Manages device lifecycle and validation
- **base.py**: Contains abstract classes for device interfaces


---

## Getting Started

### Prerequisites
- Docker and Docker Compose
- Python 3.9+
- Physical/Virtual GPIO access (for production)

### Installation
1. Clone the repository
2. Configure devices in `config.yml`
3. Build and start services:
   ```bash
   docker-compose up --build
   ```

### Configuration
Edit `config.yml` to match your hardware:
```yaml
service:
  name: "control-service"
  env: "development" # production/development (uses simulated devices in development)
  version: "1.0.0"

logging:
  level: "DEBUG"
  file: "../logs/service.log" 
  max_size_mb: 10
  backup_count: 5

gpio_devices:
  - name: "rpi1"
    type: "RPiGPIODevice"
    config:
      mode: "BCM" # GPIO numbering mode
      pins: [17, 27] # Available pins

  - name: "rockpi1"
    type: "RockPiGPIODevice"
    config:
      pins: ["GPIOA0", "GPIOA1"]

modbus_devices:
  - name: "waveshare1"
    type: "WaveshareModbusRelay"
    config:
      host: "192.168.1.100"
      port: 502
      unit_id: 1
```

### Testing
Run the test suite:
```bash
docker-compose run control-api pytest tests/ -v
```

---

## Documentation

Interactive API documentation available at `/docs` endpoint after service start.

---

## Operational Safety

1. **Pin Validation:** All GPIO operations validate pin availability from config
2. **Modbus Timeouts:** Configurable connection timeouts (default 1s)
3. **Connection Pooling:** Reuses Modbus TCP connections for efficiency
4. **State Verification:** Reads back pin/register state after write operations
5. **Error Handling:** Graceful degradation on hardware communication failures
