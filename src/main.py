import numpy as np
import sys

class Matrix:
    """A class to represent and perform operations on matrices using NumPy."""
    
    def __init__(self, data):
        """Initialize a matrix with the given data.
        
        Args:
            data: A 2D list or NumPy array representing the matrix
        """
        try:
            self.data = np.array(data, dtype=float)
            if self.data.ndim != 2:
                raise ValueError("Matrix data must be 2-dimensional")
            self.rows, self.cols = self.data.shape
        except Exception as e:
            raise ValueError(f"Invalid matrix data: {e}")
    
    def __str__(self):
        """String representation of the matrix."""
        return str(self.data)
    
    def __repr__(self):
        """Detailed representation of the matrix."""
        return f"Matrix({self.rows}x{self.cols}):\n{self.data}"
    
    def add(self, other):
        """Add two matrices.
        
        Args:
            other: Another Matrix object
            
        Returns:
            Matrix: Result of matrix addition
        """
        if not isinstance(other, Matrix):
            raise TypeError("Can only add Matrix objects")
        
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError(f"Matrix dimensions must match for addition. "
                           f"Got {self.rows}x{self.cols} and {other.rows}x{other.cols}")
        
        result_data = self.data + other.data
        return Matrix(result_data)
    
    def subtract(self, other):
        """Subtract two matrices.
        
        Args:
            other: Another Matrix object
            
        Returns:
            Matrix: Result of matrix subtraction
        """
        if not isinstance(other, Matrix):
            raise TypeError("Can only subtract Matrix objects")
        
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError(f"Matrix dimensions must match for subtraction. "
                           f"Got {self.rows}x{self.cols} and {other.rows}x{other.cols}")
        
        result_data = self.data - other.data
        return Matrix(result_data)
    
    def multiply(self, other):
        """Multiply two matrices.
        
        Args:
            other: Another Matrix object
            
        Returns:
            Matrix: Result of matrix multiplication
        """
        if not isinstance(other, Matrix):
            raise TypeError("Can only multiply Matrix objects")
        
        if self.cols != other.rows:
            raise ValueError(f"Invalid dimensions for matrix multiplication. "
                           f"First matrix columns ({self.cols}) must equal "
                           f"second matrix rows ({other.rows})")
        
        result_data = np.dot(self.data, other.data)
        return Matrix(result_data)
    
    def transpose(self):
        """Calculate the transpose of the matrix.
        
        Returns:
            Matrix: Transposed matrix
        """
        result_data = self.data.T
        return Matrix(result_data)
    
    def determinant(self):
        """Calculate the determinant of the matrix.
        
        Returns:
            float: Determinant value
        """
        if self.rows != self.cols:
            raise ValueError(f"Determinant can only be calculated for square matrices. "
                           f"Got {self.rows}x{self.cols}")
        
        return np.linalg.det(self.data)


def get_matrix_input(matrix_name):
    """Get matrix input from the user.
    
    Args:
        matrix_name: Name of the matrix for display purposes
        
    Returns:
        Matrix: Matrix object created from user input
    """
    print(f"\nEnter {matrix_name}:")
    
    while True:
        try:
            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))
            
            if rows <= 0 or cols <= 0:
                print("Rows and columns must be positive integers.")
                continue
                
            break
        except ValueError:
            print("Please enter valid integers for rows and columns.")
    
    print(f"Enter the matrix elements row by row (space-separated):")
    matrix_data = []
    
    for i in range(rows):
        while True:
            try:
                row_input = input(f"Row {i + 1}: ")
                row = [float(x) for x in row_input.split()]
                
                if len(row) != cols:
                    print(f"Please enter exactly {cols} elements.")
                    continue
                    
                matrix_data.append(row)
                break
            except ValueError:
                print("Please enter valid numbers separated by spaces.")
    
    return Matrix(matrix_data)


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("         MATRIX OPERATIONS TOOL")
    print("="*50)
    print("1. Matrix Addition")
    print("2. Matrix Subtraction")
    print("3. Matrix Multiplication")
    print("4. Matrix Transpose")
    print("5. Matrix Determinant")
    print("6. Exit")
    print("="*50)


def main():
    """Main function to run the Matrix Operations Tool."""
    print("Welcome to the Matrix Operations Tool!")
    print("This tool performs various matrix operations using NumPy.")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '6':
                print("\nThank you for using the Matrix Operations Tool!")
                sys.exit(0)
            
            elif choice == '1':  # Addition
                print("\n--- MATRIX ADDITION ---")
                matrix1 = get_matrix_input("first matrix")
                matrix2 = get_matrix_input("second matrix")
                
                result = matrix1.add(matrix2)
                print(f"\nFirst Matrix:\n{matrix1}")
                print(f"\nSecond Matrix:\n{matrix2}")
                print(f"\nResult (A + B):\n{result}")
            
            elif choice == '2':  # Subtraction
                print("\n--- MATRIX SUBTRACTION ---")
                matrix1 = get_matrix_input("first matrix")
                matrix2 = get_matrix_input("second matrix")
                
                result = matrix1.subtract(matrix2)
                print(f"\nFirst Matrix:\n{matrix1}")
                print(f"\nSecond Matrix:\n{matrix2}")
                print(f"\nResult (A - B):\n{result}")
            
            elif choice == '3':  # Multiplication
                print("\n--- MATRIX MULTIPLICATION ---")
                print("Note: For A × B, columns of A must equal rows of B")
                matrix1 = get_matrix_input("first matrix")
                matrix2 = get_matrix_input("second matrix")
                
                result = matrix1.multiply(matrix2)
                print(f"\nFirst Matrix:\n{matrix1}")
                print(f"\nSecond Matrix:\n{matrix2}")
                print(f"\nResult (A × B):\n{result}")
            
            elif choice == '4':  # Transpose
                print("\n--- MATRIX TRANSPOSE ---")
                matrix = get_matrix_input("matrix")
                
                result = matrix.transpose()
                print(f"\nOriginal Matrix:\n{matrix}")
                print(f"\nTranspose:\n{result}")
            
            elif choice == '5':  # Determinant
                print("\n--- MATRIX DETERMINANT ---")
                print("Note: Determinant can only be calculated for square matrices")
                matrix = get_matrix_input("square matrix")
                
                det = matrix.determinant()
                print(f"\nMatrix:\n{matrix}")
                print(f"\nDeterminant: {det:.6f}")
            
            else:
                print("Invalid choice! Please enter a number between 1 and 6.")
                
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            print("Thank you for using the Matrix Operations Tool!")
            sys.exit(0)
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again.")
        
        # Ask if user wants to continue
        while True:
            continue_choice = input("\nWould you like to perform another operation? (y/n): ").lower().strip()
            if continue_choice in ['y', 'yes']:
                break
            elif continue_choice in ['n', 'no']:
                print("\nThank you for using the Matrix Operations Tool!")
                sys.exit(0)
            else:
                print("Please enter 'y' for yes or 'n' for no.")


if __name__ == "__main__":
    main()
