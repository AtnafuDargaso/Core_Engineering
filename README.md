# Package Sorting System

A robust package classification system for Smarter Technology's robotic automation factory.

## Overview

This system sorts packages into three categories based on their physical properties:
- **STANDARD**: Normal packages that can be handled automatically
- **SPECIAL**: Packages that are either bulky OR heavy (require special handling)
- **REJECTED**: Packages that are both bulky AND heavy (cannot be processed)

## Classification Rules

### Bulky Package
A package is considered **bulky** if:
- Its volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
- Any single dimension ≥ 150 cm

### Heavy Package
A package is considered **heavy** if:
- Its mass ≥ 20 kg

### Sorting Logic
- **REJECTED**: Both bulky AND heavy
- **SPECIAL**: Either bulky OR heavy (but not both)
- **STANDARD**: Neither bulky nor heavy

## Installation

No external dependencies required! Uses only Python standard library.

```bash
# Clone or download the files
git clone <your-repo-url>
cd package-sorting-system
```

## Usage

### Basic Usage

```python
from package_sorter import sort

# Standard package
result = sort(100, 100, 100, 10)  # Returns: "STANDARD"

# Bulky package (dimension >= 150cm)
result = sort(150, 100, 100, 10)  # Returns: "SPECIAL"

# Heavy package (mass >= 20kg)
result = sort(100, 100, 100, 20)  # Returns: "SPECIAL"

# Rejected package (both bulky and heavy)
result = sort(150, 100, 100, 20)  # Returns: "REJECTED"
```

### Run Demo

```bash
python package_sorter.py
```

### Run Tests

```bash
python test_package_sorter.py
```

For verbose test output:
```bash
python test_package_sorter.py -v
```

## Function Signature

```python
def sort(width, height, length, mass) -> str
```

**Parameters:**
- `width` (float): Package width in centimeters
- `height` (float): Package height in centimeters  
- `length` (float): Package length in centimeters
- `mass` (float): Package mass in kilograms

**Returns:**
- `str`: One of "STANDARD", "SPECIAL", or "REJECTED"

**Raises:**
- `ValueError`: If any dimension or mass is <= 0

## Test Coverage

The test suite includes:
- ✅ Standard package classification
- ✅ Bulky packages (by volume)
- ✅ Bulky packages (by dimension)
- ✅ Heavy packages
- ✅ Rejected packages
- ✅ Edge cases and boundary conditions
- ✅ Invalid input handling
- ✅ Realistic package scenarios

**Total: 30+ test cases**

## Examples

| Dimensions (W×H×L) | Mass | Volume | Classification | Reason |
|-------------------|------|---------|----------------|---------|
| 100×100×100 cm | 10 kg | 1,000,000 cm³ | STANDARD | Just at volume threshold |
| 150×100×100 cm | 10 kg | 1,500,000 cm³ | SPECIAL | Dimension ≥ 150cm |
| 100×100×100 cm | 20 kg | 1,000,000 cm³ | SPECIAL | Mass ≥ 20kg |
| 150×100×100 cm | 20 kg | 1,500,000 cm³ | REJECTED | Both bulky & heavy |
| 101×101×98 cm | 10 kg | 1,000,898 cm³ | SPECIAL | Volume > 1M |
| 200×30×30 cm | 15 kg | 180,000 cm³ | SPECIAL | Dimension ≥ 150cm |

## Code Quality Features

- ✅ Clear, self-documenting code
- ✅ Comprehensive docstrings
- ✅ Input validation
- ✅ Edge case handling
- ✅ Type hints in documentation
- ✅ PEP 8 compliant
- ✅ Extensive test coverage
- ✅ Realistic test scenarios

## Time Complexity

- **O(1)** - Constant time complexity
- Simple arithmetic operations and comparisons only

## Space Complexity

- **O(1)** - Constant space complexity
- No data structures that grow with input

## Author

Created as a technical assessment solution for Smarter Technology

## License

MIT License - Feel free to use for educational purposes
