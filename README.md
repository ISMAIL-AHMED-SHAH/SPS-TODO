# Todo Console Application

A command-line todo application with virtual environment setup.

## Setup Instructions

### Prerequisites

- Python 3.10+ installed
- Network connectivity to install dependencies

### Quick Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Run the appropriate setup script for your platform:

   **For Unix-like systems (Linux/macOS):**
   ```bash
   ./setup/setup.sh
   ```

   **For Windows:**
   ```cmd
   setup\setup.bat
   ```

   **Cross-platform (using Python):**
   ```bash
   python setup/setup.py
   ```

3. The setup script will:
   - Check your Python version
   - Create a virtual environment in `./venv`
   - Install required dependencies from requirements.txt
   - Generate activation scripts for your platform
   - Verify the setup completion

### Using the Application

After setup, you can activate the environment and run the application:

**On Unix-like systems:**
```bash
source ./venv/bin/activate
python src/todo_app.py
```

**On Windows:**
```cmd
.\venv\Scripts\activate.bat
python src\todo_app.py
```

Or use the generated activation scripts:
- Unix: `source scripts/activate_env.sh`
- Windows: `scripts\activate_env.bat`

## Project Structure

- `setup/` - Setup scripts for different platforms
  - `setup.py` - Main Python setup script (cross-platform)
  - `setup.sh` - Unix shell setup script
  - `setup.bat` - Windows batch setup script
- `scripts/` - Utility scripts
  - `activate_env.sh` - Unix environment activation script
  - `activate_env.bat` - Windows environment activation script
- `src/` - Source code for the Todo Console Application
- `venv/` - Virtual environment (created during setup)
- `requirements.txt` - Python dependencies

## Troubleshooting

### Common Issues

1. **Python not found:**
   - Ensure Python 3.10+ is installed and in your PATH
   - Verify with `python --version` or `python3 --version`

2. **Permission errors:**
   - On Unix-like systems: ensure you have write permissions in the project directory
   - On Windows: try running the command prompt as administrator
   - Make setup scripts executable: `chmod +x setup/setup.sh`

3. **'uv' tool not found:**
   - The setup will automatically fall back to 'venv'
   - To install 'uv': `pip install uv`

4. **Virtual environment not activating:**
   - Check that the `venv` directory was created
   - Verify you're running the activation command from the project root

### Error Codes

Setup scripts return the following error codes:
- `0` - Success
- `1` - Python not found
- `2` - Python version too old
- `3` - Environment creation failed
- `4` - Dependencies installation failed
- `5` - Dependency verification failed

## In-Memory Only Limitation

This application uses in-memory storage only. All tasks will be lost when the application exits. This is intentional for simplicity and to focus on the core functionality without the complexity of file/database persistence.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes in the virtual environment
4. Test your changes
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.