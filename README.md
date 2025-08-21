# Matrix Operations Tool

A comprehensive Python-based tool for performing matrix operations using **NumPy**. This interactive command-line application provides an easy-to-use interface for various matrix computations.

## Features
✨ **Complete Implementation** - All features are fully implemented and tested!

- **Matrix Addition** - Add two matrices of the same dimensions
- **Matrix Subtraction** - Subtract two matrices of the same dimensions  
- **Matrix Multiplication** - Multiply two matrices (with proper dimension validation)
- **Matrix Transpose** - Calculate the transpose of any matrix
- **Determinant Calculation** - Calculate determinant of square matrices
- **Input Validation** - Comprehensive error handling and user input validation
- **Interactive Interface** - User-friendly command-line interface with clear prompts

## Requirements
- Python 3.6 or higher
- NumPy library

## Quick Start

### Method 1: Using Makefile (Recommended)
```bash
# Install dependencies
make install

# Run the application
make run

# Run tests
make test

# See all available commands
make help
```

### Method 2: Manual Setup
```bash
# Install dependencies
pip3 install -r requirements.txt

# Run the application
python3 src/main.py
```

## How to Use

1. **Start the application** using one of the methods above
2. **Choose an operation** from the menu (1-6)
3. **Input your matrices** by specifying dimensions and entering values
4. **View the results** displayed in a clear format
5. **Continue or exit** as desired

### Example Usage
```
==================================================
         MATRIX OPERATIONS TOOL
==================================================
1. Matrix Addition
2. Matrix Subtraction  
3. Matrix Multiplication
4. Matrix Transpose
5. Matrix Determinant
6. Exit
==================================================

Enter your choice (1-6): 1

--- MATRIX ADDITION ---

Enter first matrix:
Enter number of rows: 2
Enter number of columns: 2
Enter the matrix elements row by row (space-separated):
Row 1: 1 2
Row 2: 3 4

Enter second matrix:
Enter number of rows: 2
Enter number of columns: 2
Enter the matrix elements row by row (space-separated):
Row 1: 5 6
Row 2: 7 8

First Matrix:
[[1. 2.]
 [3. 4.]]

Second Matrix:
[[5. 6.]
 [7. 8.]]

Result (A + B):
[[ 6.  8.]
 [10. 12.]]
```

## Project Structure
```
Matrix_Operations_Tool/
├── src/
│   └── main.py          # Main application code
├── requirements.txt     # Python dependencies
├── Makefile            # Build and run commands
└── README.md           # Project documentation
```

## Features in Detail

### Matrix Class
- Robust matrix creation with validation
- Support for various input formats (lists, NumPy arrays)
- Comprehensive error handling for invalid data

### Operations
- **Addition/Subtraction**: Validates matching dimensions
- **Multiplication**: Validates compatible dimensions (columns of A = rows of B)
- **Transpose**: Works with any matrix dimensions
- **Determinant**: Only for square matrices with clear error messages

### User Interface
- Clear, intuitive menu system
- Step-by-step input guidance
- Detailed error messages and recovery
- Option to perform multiple operations
- Graceful exit handling (Ctrl+C support)

## Error Handling
The application includes comprehensive error handling for:
- Invalid matrix dimensions
- Incompatible matrix operations
- Non-numeric input values
- Empty or malformed input
- Keyboard interrupts

## Testing
Run the built-in tests to verify all functionality:
```bash
make test
```

## Contributing
Feel free to extend this tool with additional matrix operations like:
- Matrix inversion
- Eigenvalue calculation
- Matrix decomposition
- And more!
