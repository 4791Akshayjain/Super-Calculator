from __future__ import annotations

import os
from pathlib import Path

# ==========================================================
# Application
# ==========================================================

APPLICATION_NAME: str = "Super Calculator"

APPLICATION_VERSION: str = "2.0.0"

WINDOW_TITLE: str = APPLICATION_NAME

# ============================================================================
# Window Configuration
# ============================================================================

WINDOW_WIDTH: int = 1000
WINDOW_HEIGHT: int = 700

MIN_WINDOW_WIDTH: int = 900
MIN_WINDOW_HEIGHT: int = 600

# ============================================================================
# User Interface
# ============================================================================

DEFAULT_FONT_SIZE: int = 11
TITLE_FONT_SIZE: int = 16
STATUS_FONT_SIZE: int = 10

# ============================================================================
# Paths
# ============================================================================

# Folder containing this file (inside the PyInstaller bundle)
PROJECT_ROOT: Path = Path(__file__).resolve().parent

# Read-only application assets
ASSETS_FOLDER: Path = PROJECT_ROOT / "assets"

# Writable user data folder
USER_DATA_FOLDER: Path = (
    Path(os.environ["LOCALAPPDATA"])
    / APPLICATION_NAME
)

RESULTS_FOLDER: Path = USER_DATA_FOLDER / "results"
HISTORY_FOLDER: Path = USER_DATA_FOLDER / "history"

WINDOW_ICON: Path = ASSETS_FOLDER / "icon.ico"

# ============================================================================
# Output Files
# ============================================================================

OUTPUT_FILE_EXTENSION: str = ".txt"
OUTPUT_ENCODING: str = "utf-8"

DEFAULT_RESULT_FILENAME: str = "Result"

OUTPUT_WRITE_CHUNK_SIZE: int = 1_000_000

# ============================================================================
# Automatic File Opening
# ============================================================================

AUTO_OPEN_RESULT_LIMIT: int = 100_000_000

# ============================================================================
# Problem Files (solve from a .txt file)
# ============================================================================

# Lines starting with this prefix are ignored when reading a problem file.
PROBLEM_COMMENT_PREFIX: str = "#"

# Added to the problem file's name to build the solution file's name,
# e.g. problems.txt -> problems_solution.txt
SOLUTION_FILE_SUFFIX: str = "_solution"

# Filter shown in the Open / Save As dialogs.
FILE_DIALOG_FILTER: str = "Text files (*.txt);;All files (*)"

# ============================================================================
# Calculation Limits
# ============================================================================

MAX_RESULT_DIGITS: int = 2_147_481_500

INTERNAL_EXTRA_PRECISION: int = 10

DEFAULT_CONSTANT_PRECISION: int = 50

# ============================================================================
# Parser Configuration
# ============================================================================

LEFT_PARENTHESIS: str = "("
RIGHT_PARENTHESIS: str = ")"

DECIMAL_POINT: str = "."

POWER_OPERATOR: str = "^"

# ============================================================================
# Supported Constants
# ============================================================================

PI_SYMBOL: str = "π"
E_SYMBOL: str = "e"

# ============================================================================
# Supported Unary Operators
# ============================================================================

FACTORIAL_SYMBOL: str = "!"
SQUARE_ROOT_SYMBOL: str = "√"

# ============================================================================
# Supported Binary Operators
# ============================================================================

ADDITION_OPERATOR: str = "+"
SUBTRACTION_OPERATOR: str = "-"
MULTIPLICATION_OPERATOR: str = "*"
DIVISION_OPERATOR: str = "/"
INTEGER_DIVISION_OPERATOR: str = "//"
MODULUS_OPERATOR: str = "%"
POWER_TOWER_SEPARATOR: str = "^"

# ============================================================================
# Function Names
# ============================================================================

PRIME_FUNCTION_NAME: str = "Prime"

# ============================================================================
# Safety Limits
# ============================================================================

MAX_EXPRESSION_LENGTH: int = 100_000

MAX_AST_DEPTH: int = 10_000

# ============================================================================
# Logging
# ============================================================================

ENABLE_DEBUG_LOGGING: bool = False

# ============================================================================
# History
# ============================================================================

ENABLE_HISTORY: bool = True

# ============================================================================
# Result Formatting
# ============================================================================

RESULT_HEADER_SEPARATOR: str = "=" * 80

TIMESTAMP_FORMAT: str = "%Y-%m-%d %H:%M:%S"

# ============================================================================
# File Naming
# ============================================================================

INVALID_FILENAME_CHARACTERS: tuple[str, ...] = (
    "<",
    ">",
    ":",
    "\"",
    "/",
    "\\",
    "|",
    "?",
    "*",
)

MAX_FILENAME_LENGTH: int = 200

# ============================================================================
# Decimal Module
# ============================================================================

DECIMAL_GUARD_DIGITS: int = 5

# ============================================================================
# Operating System
# ============================================================================

SUPPORTED_PLATFORM: str = "Windows"

# ============================================================================
# Startup
# ============================================================================

CREATE_REQUIRED_DIRECTORIES_ON_STARTUP: bool = True