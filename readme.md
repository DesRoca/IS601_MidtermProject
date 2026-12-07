# IS601 Midterm Project: Enhanced Calculator Command-Line Application

## Objective

The objective of this project was to develop an enhanced calculator application with various arithmetic operations, an interactive command-line interface (REPL), and robust error handling. The application uses several design patterns, including Factory, Memento, and Observer, and implements features such as undo/redo functionality, calculation history management, logging, and automated testing through a CI/CD pipeline. Additional enhancements were also incorporated to improve the application's functionality and user experience.

## Features

- **Arithmetic operations:** Addition, subtraction, multiplication, and division.
- **Additional operations:** Power, root, modulus, integer division, percentage calculation, and absolute difference.
- **Command-line interface:** Interactive REPL (Read-Eval-Print Loop)
- **Input validation and error handling:** Validates numerical inputs and handles invalid operations, division by zero, and other errors.
- **Calculation history:** Stores calculation results and timestamps and supports saving and loading history using CSV files.
- **Undo and redo:** Allows users to undo previous calculations and restore undone calculations.
- **Logging:** Records application events and calculation activity in a log file.
- **Automatic saving:** Supports automatically saving calculation history when new calculations are performed.
- **Configuration management:** Uses environment variables and a `.env` file to configure application settings.
- **Unit testing:** Uses pytest and pytest-cov to test functionality and measure code coverage.
- **Continuous integration:** Uses GitHub Actions to run automated tests and enforce a minimum coverage requirement.
- **Color-coded output (Optional Feature):** Uses Colorama to distinguish prompts, successful calculations, warnings, and errors.
- **Design patterns:** Implements Factory, Memento, Observer, and Command patterns to organize application functionality.
- **Command queue:** Allows users to queue multiple calculations and execute them together.
- **Dynamic help system:** Uses the Decorator Pattern to provide automatically generated help information for available calculator operations.

## Technologies Used

- Python
- pytest and pytest-cov
- pandas
- Colorama
- python-dotenv
- Git and GitHub Actions

## Installation Instructions

### 1. Clone the repository

Clone the repository and navigate to the project directory:

```bash
git clone git@github.com:DesRoca/IS601_MidtermProject.git
cd IS601_MidtermProject
```

### 2. Create a virtual environment

Create a Python virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment on macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

Upgrade pip and install the project dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Make sure the virtual environment is activated before installing dependencies or running the application.

## Configuration Setup

The application uses a `.env` file to manage configuration settings. This allows users to customize application behavior without modifying the source code.

### 1. Create the `.env` file

Create a file named `.env` in the project root directory, alongside `main.py`.

```bash
touch .env
```

### 2. Configure environment variables

The following variables are used for configuring the application. The application can use default values when optional settings are not provided.

```dotenv
CALCULATOR_BASE_DIR=.
CALCULATOR_MAX_HISTORY_SIZE=100
CALCULATOR_AUTO_SAVE=true
CALCULATOR_PRECISION=10
CALCULATOR_MAX_INPUT_VALUE=1e999
CALCULATOR_DEFAULT_ENCODING=utf-8

CALCULATOR_LOG_DIR=logs
CALCULATOR_LOG_FILE=logs/calculator.log
CALCULATOR_HISTORY_DIR=history
CALCULATOR_HISTORY_FILE=history/calculator_history.csv
```

These variables control the calculator's configuration:
- CALCULATOR_BASE_DIR: Base directory for application files.
- CALCULATOR_MAX_HISTORY_SIZE: Maximum number of calculations retained.
- CALCULATOR_AUTO_SAVE: Enables or disables automatic history saving.
- CALCULATOR_PRECISION: Number of decimal places displayed.
- CALCULATOR_MAX_INPUT_VALUE: Maximum permitted numerical input.
- CALCULATOR_DEFAULT_ENCODING: Encoding used for file operations.
- CALCULATOR_LOG_DIR and CALCULATOR_LOG_FILE: Logging directory and file location.
- CALCULATOR_HISTORY_DIR and CALCULATOR_HISTORY_FILE: History directory and CSV file location.

You can adjust these values to suit your needs. Make sure the values follow the expected formats for each setting.

### 3. Protect the `.env` file

The `.env` file contains local configuration and should not be committed to version control.

Add the following entries to `.gitignore` if they are not already present:

```gitignore
.env
venv/
__pycache__/
.pytest_cache/
.coverage
htmlcov/
logs/
```

The application can create the log and history directories automatically when needed.

## Usage Guide

### Starting the application

Run the calculator from the project root directory:

```bash
python3 main.py
```

The calculator starts an interactive command-line interface. Enter a supported command to perform an operation or manage calculation history.

### Calculation commands

The calculator supports the following operations:

| Command | Description |
|---|---|
| `add` | Adds two numbers. |
| `subtract` | Subtracts the second number from the first. |
| `multiply` | Multiplies two numbers. |
| `divide` | Divides the first number by the second. |
| `power` | Raises the first number to the power of the second. |
| `root` | Calculates the nth root of the first number, using the second as the root degree. |
| `modulus` | Calculates the remainder. |
| `int_divide` | Performs integer division. |
| `percent` | Calculates what percentage the first number is of the second. |
| `abs_diff` | Calculates the absolute difference between two numbers. |

To perform a calculation, enter the operation and provide the two numbers when prompted.

Example:

```text
Enter command: add
First number: 5
Second number: 3
Result: 8
```

Enter `cancel` at either number prompt to cancel the current calculation.

### History and application commands

| Command | Description |
|---|---|
| `help` | Displays available commands and usage instructions. |
| `history` | Displays the calculation history. |
| `last` | Displays the most recent calculation. |
| `clear` | Clears the calculation history. |
| `undo` | Reverts the most recent calculation. |
| `redo` | Restores a previously undone calculation. |
| `save` | Manually saves calculation history to a CSV file. |
| `load` | Loads calculation history from the saved CSV file. |
| `queue` | Adds a calculation to the command queue without executing it immediately. |
| `run_queue` | Executes all calculations currently in the command queue. |
| `exit` | Saves history as configured and exits the application. |

The command queue allows multiple calculations to be added and executed together. When using `queue`, the application prompts for the operation and its two operands. Enter `run_queue` to execute the queued calculations.

The interface uses color-coded messages to make prompts, successful calculations, warnings, and errors easier to distinguish.

### Error handling

The calculator validates user input and displays appropriate error messages when an operation cannot be completed.

## Logging

The application uses Python's built-in `logging` module to record important application events and errors.

### Log file location

By default, log output is stored in:

```text
logs/calculator.log
```

The log directory and file location can be configured through the application's configuration settings and supported environment variables.

### Log contents

The log records events such as:

- Calculator initialization.
- Logging initialization.
- Operation selection and calculation activity.
- History management and saving.
- Warnings and errors encountered during execution.

Log entries use timestamps, severity levels, and descriptive messages to help with troubleshooting.

The application configures logging at the INFO level. The log directory is created automatically when necessary.

### Run the full test suite

pytest