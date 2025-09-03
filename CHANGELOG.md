# Changelog

All notable changes to the Control Management Service will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial release of Control Management Service
- FastAPI-based REST API for hardware control
- GPIO device support (Raspberry Pi, Rock Pi)
- Modbus TCP device support
- Device registry for centralized management
- Health check endpoints
- Docker containerization
- Comprehensive logging system
- Hardware abstraction layer
- Safety management and resource cleanup

### Features
- Multi-protocol support (GPIO and Modbus)
- Unified interface for different device types
- Atomic read/write operations
- Connection pooling for Modbus devices
- Configurable device definitions via YAML
- Structured logging with configurable levels
- Docker Compose deployment ready
- Privileged container support for hardware access

### Security
- Input validation for all API endpoints
- Pin/register validation before operations
- Safe command execution with parameter validation
- Resource cleanup on service shutdown
