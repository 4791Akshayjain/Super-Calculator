# 🧮 Super Calculator

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python)
![PySide6](https://img.shields.io/badge/PySide6-GUI-success?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## Overview

**Super Calculator** is a high-performance desktop calculator built with **Python** and **PySide6**, specifically designed for working with **extremely large numbers**.

Unlike ordinary calculators that are limited by fixed-size integer types, Super Calculator can perform calculations involving numbers containing **thousands, millions, or even billions of digits** (subject to available system memory).

The application focuses on **large-number arithmetic** rather than symbolic mathematics, making it useful for learning, experimentation, and handling calculations that are impossible in standard desktop calculators.

---

# ✨ Features

- 🚀 Supports extremely large integers
- ⚡ High-performance calculations
- 🎯 High-precision arithmetic
- ➕ Addition
- ➖ Subtraction
- ✖ Multiplication
- ➗ Division
- 🧮 Integer Division
- % Modulus
- ⬆ Power
- √ Square Root
- ⁿ√ Nth Root
- ! Factorial
- 🔍 Prime Number Testing
- 📜 Calculation History
- 💾 Save Results to Text Files
- 🖥️ Modern PySide6 User Interface
- 📂 Automatic Result Management
- ⚙️ Windows Desktop Application

---



# 🧮 Example Calculations

Super Calculator is designed to handle calculations that are well beyond the capabilities of ordinary calculators.

## Basic Arithmetic

```
123456789123456789 + 987654321987654321
```

```
999999999999999999 × 888888888888888888
```

```
100000000000000000000000 ÷ 125
```

---

## Very Large Powers

```
2^100000
```

```
999999999^5000
```

```
123456789^12345
```

---

## Huge Factorials

```
100!
```

```
1000!
```

```
100000!
```

```
1000000!
```

---

## Square Roots

```
√(999999999999999999999999999999999999999)
```

```
√(10^100000)
```

---

## Nth Roots

```
3√27
```

```
10√10000000000
```

```
25√(10^250)
```

---

## Prime Number Testing

```
Prime(97)
```

```
Prime(9999999967)
```

```
Prime(999999999999999989)
```

---

## Integer Division

```
100 // 3
```

```
999999999999999999999 // 97
```

---

## Modulus

```
100 % 7
```

```
999999999999999999999 % 97
```

---

## Extremely Large Expressions

```
((9999999999999999^25) + (100000!)) / 125
```

```
(2^100000) + (3^50000) - (10000!)
```

```
((10^1000000) + (99999999999999999^5))
```

These examples demonstrate calculations involving values that are impractical or impossible for conventional desktop calculators.

---

# 📦 Requirements

- Python 3.13 or later
- Windows
- PySide6

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🚀 Running From Source

Clone the repository

```bash
git clone https://github.com/4791Akshayjain/Super-Calculator.git
```

Move into the project directory

```bash
cd Super-Calculator
```

Run the application

```bash
python main.py
```

---

# 🔨 Building the Executable

This project uses **PyInstaller** to generate a standalone Windows executable.

Example command:

```bash
pyinstaller --clean --windowed --collect-all PySide6 --name "Super Calculator" main.py
```

The generated executable will be placed inside the **dist** folder.

---

# 💿 Creating a Windows Installer

The repository also includes an **Inno Setup (.iss)** script.

If you are familiar with **Inno Setup**, you can easily generate your own Windows installer.

### Steps

1. Install **Inno Setup**
2. Open the included `.iss` file.
3. Verify that the paths match your local project.
4. Compile the script.
5. A Windows installer (`.exe`) will be generated automatically.

This allows anyone to create a professional Windows installer directly from the repository.

---

# 📁 Project Structure

```
Super Calculator/
│
├── assets/
│
├── operations/
│
├── main.py
├── calculator_engine.py
├── parser.py
├── tokenizer.py
├── evaluator.py
├── operation_registry.py
├── config.py
├── requirements.txt
├── Super Calculator.spec
├── setup.iss
├── README.md
│
├── build/
└── dist/
```

---

# 🛠️ Technologies Used

- Python 3.13
- PySide6
- Decimal Module
- PyInstaller
- Inno Setup

---

# 📈 Future Improvements

- Scientific Calculator Mode
- Additional Mathematical Functions
- More Number Theory Functions
- Custom Themes
- Keyboard Shortcuts
- Performance Optimizations
- Cross-Platform Support (Linux & macOS)

---

# 🤝 Contributing

Contributions, suggestions, bug reports, and feature requests are welcome.

If you find a bug or have an idea for improving Super Calculator, feel free to open an issue or submit a pull request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Akshay Jain**

GitHub

https://github.com/4791Akshayjain

---

# ⭐ Support the Project

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.

It helps others discover the project and motivates future development.

---

# 📝 Notes

- Super Calculator is designed primarily for **extremely large number calculations** rather than symbolic algebra.
- The maximum size of a calculation depends on your system's available RAM and processing power.
- The repository includes an **Inno Setup (.iss)** script so users familiar with Inno Setup can build their own Windows installer.
- The **dist** folder contains the standalone executable generated with PyInstaller for users who want to run the application without installing Python.
