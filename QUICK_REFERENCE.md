# Quick Reference Guide

## Running the Solution

### 1. Run Tests
```bash
python test_package_sorter.py -v
```

### 2. Run Demo
```bash
python package_sorter.py
```

### 3. Use in Code
```python
from package_sorter import sort

result = sort(width=100, height=100, length=100, mass=20)
print(result)  # Output: "REJECTED"
```

## Classification Quick Reference

| Condition | Volume | Any Dimension | Mass | Result |
|-----------|--------|---------------|------|--------|
| Standard | < 1M cm³ | All < 150 cm | < 20 kg | **STANDARD** |
| Bulky (volume) | ≥ 1M cm³ | All < 150 cm | < 20 kg | **SPECIAL** |
| Bulky (dimension) | Any | ≥ 150 cm | < 20 kg | **SPECIAL** |
| Heavy | < 1M cm³ | All < 150 cm | ≥ 20 kg | **SPECIAL** |
| Both | ≥ 1M cm³ | - | ≥ 20 kg | **REJECTED** |
| Both | - | ≥ 150 cm | ≥ 20 kg | **REJECTED** |

## Key Thresholds

- **Volume**: 1,000,000 cm³ (≥ means bulky)
- **Dimension**: 150 cm (≥ means bulky)
- **Mass**: 20 kg (≥ means heavy)

## Example Calculations

```python
# 100×100×100 = 1,000,000 cm³ (exactly at threshold = BULKY)
sort(100, 100, 100, 10)  # → "SPECIAL"

# 99×99×100 = 980,100 cm³ (under threshold)
sort(99, 99, 100, 10)    # → "STANDARD"

# 150 cm dimension = BULKY (regardless of volume)
sort(150, 10, 10, 10)    # → "SPECIAL"

# 20 kg = HEAVY
sort(50, 50, 50, 20)     # → "SPECIAL"

# Both bulky AND heavy = REJECTED
sort(100, 100, 100, 20)  # → "REJECTED"
```

## Test Results

✅ All 30+ test cases passing
✅ Edge cases covered
✅ Input validation included
✅ Error handling implemented
