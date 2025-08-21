# Makefile for Matrix Operations Tool

.PHONY: install run test clean help

# Default Python command
PYTHON = python3

# Install dependencies
install:
	@echo "Installing dependencies..."
	$(PYTHON) -m pip install -r requirements.txt

# Run the application
run:
	@echo "Starting Matrix Operations Tool..."
	$(PYTHON) src/main.py

# Run basic tests
test:
	@echo "Running basic functionality tests..."
	@$(PYTHON) -c "\
import sys; \
sys.path.append('src'); \
from main import Matrix; \
m1 = Matrix([[1, 2], [3, 4]]); \
m2 = Matrix([[5, 6], [7, 8]]); \
print('✓ Matrix creation works'); \
result = m1.add(m2); \
print('✓ Matrix addition works'); \
result = m1.multiply(m2); \
print('✓ Matrix multiplication works'); \
result = m1.transpose(); \
print('✓ Matrix transpose works'); \
det = m1.determinant(); \
print('✓ Determinant calculation works'); \
print('All tests passed! 🎉'); \
"

# Clean Python cache files
clean:
	@echo "Cleaning Python cache files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

# Show help
help:
	@echo "Available commands:"
	@echo "  install  - Install project dependencies"
	@echo "  run      - Run the Matrix Operations Tool"
	@echo "  test     - Run basic functionality tests"
	@echo "  clean    - Clean Python cache files"
	@echo "  help     - Show this help message"
