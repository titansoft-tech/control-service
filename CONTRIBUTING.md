# Contributing to Control Management Service

Thank you for your interest in contributing to the Control Management Service! This document provides guidelines and information for contributors.

## How to Contribute

### Reporting Issues

- Use the GitHub issue tracker to report bugs or request features
- Provide clear, detailed descriptions of the issue
- Include steps to reproduce bugs when possible
- Specify your environment (OS, Python version, hardware setup)

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch from `main`
3. Make your changes following the coding standards below
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request with a clear description

### Coding Standards

- Follow PEP 8 for Python code style
- Use type hints where appropriate
- Write clear, descriptive commit messages
- Include docstrings for functions and classes
- Keep functions focused and reasonably sized

### Testing

- Write unit tests for new functionality
- Ensure existing tests continue to pass
- Test with both simulated and real hardware when possible
- Update documentation for API changes

### Hardware Testing

- Test GPIO functionality on appropriate hardware (Raspberry Pi, Rock Pi)
- Test Modbus communication with actual devices when possible
- Document any hardware-specific considerations

## Development Setup

1. Clone the repository
2. Create a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Copy and configure `src/config.yaml`
5. Run tests: `pytest`

## Questions?

Feel free to open an issue for questions about contributing or the project in general.
