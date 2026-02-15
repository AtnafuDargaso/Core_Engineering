"""
Package Sorting System for Smarter Technology's Robotic Automation Factory

This module implements a package classification system that sorts packages into
STANDARD, SPECIAL, or REJECTED categories based on their physical properties.
"""

def sort(width, height, length, mass):
    """
    Sort packages into appropriate stacks based on volume and mass criteria.
    
    Args:
        width (float): Package width in centimeters
        height (float): Package height in centimeters
        length (float): Package length in centimeters
        mass (float): Package mass in kilograms
    
    Returns:
        str: Stack name - "STANDARD", "SPECIAL", or "REJECTED"
    
    Classification Rules:
        - Bulky: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - Heavy: mass >= 20 kg
        - REJECTED: both bulky AND heavy
        - SPECIAL: either bulky OR heavy (but not both)
        - STANDARD: neither bulky nor heavy
    
    Examples:
        >>> sort(100, 100, 100, 10)
        'STANDARD'
        >>> sort(150, 100, 100, 10)
        'SPECIAL'
        >>> sort(100, 100, 100, 20)
        'SPECIAL'
        >>> sort(150, 100, 100, 20)
        'REJECTED'
    """
    # Input validation
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("All dimensions and mass must be positive values")
    
    # Calculate volume
    volume = width * height * length
    
    # Determine if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    # Determine if package is heavy
    is_heavy = mass >= 20
    
    # Classification logic
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    # Quick demonstration
    print("Package Sorting System Demo")
    print("-" * 40)
    
    test_cases = [
        (50, 50, 50, 10, "STANDARD"),
        (150, 100, 100, 10, "SPECIAL (bulky by dimension)"),
        (100, 100, 100, 20, "REJECTED (bulky by volume + heavy)"),
        (150, 100, 100, 20, "REJECTED (bulky + heavy)"),
        (100, 100, 100, 19, "SPECIAL (bulky by volume)"),
        (50, 50, 50, 20, "SPECIAL (heavy only)"),
    ]
    
    for width, height, length, mass, description in test_cases:
        result = sort(width, height, length, mass)
        volume = width * height * length
        print(f"W={width:3} H={height:3} L={length:3} M={mass:4}kg Vol={volume:>10} -> {result:8} ({description})")
