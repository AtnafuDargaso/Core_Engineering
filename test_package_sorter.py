"""
Comprehensive test suite for the package sorting system.

Tests cover:
- Standard packages
- Bulky packages (by volume and dimension)
- Heavy packages
- Rejected packages
- Edge cases and boundary conditions
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test suite for package sorting functionality"""
    
    def test_standard_packages(self):
        """Test packages that should be classified as STANDARD"""
        # Small package
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        
        # Medium package (under volume threshold)
        self.assertEqual(sort(99, 99, 99, 10), "STANDARD")
        
        # Just under all thresholds
        self.assertEqual(sort(149, 40, 149, 19.9), "STANDARD")
    
    def test_bulky_by_volume(self):
        """Test packages that are bulky due to volume >= 1,000,000 cm³"""
        # Exactly at volume threshold (1M is bulky)
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Just over volume threshold
        self.assertEqual(sort(101, 100, 100, 10), "SPECIAL")  # 1,010,000
        
        # Large volume, all dimensions under 150cm
        self.assertEqual(sort(120, 120, 70, 15), "SPECIAL")  # 1,008,000
        
    def test_bulky_by_dimension(self):
        """Test packages that are bulky due to any dimension >= 150 cm"""
        # Width at threshold
        self.assertEqual(sort(150, 10, 10, 5), "SPECIAL")
        
        # Height at threshold
        self.assertEqual(sort(10, 150, 10, 5), "SPECIAL")
        
        # Length at threshold
        self.assertEqual(sort(10, 10, 150, 5), "SPECIAL")
        
        # Multiple dimensions over threshold
        self.assertEqual(sort(150, 150, 150, 5), "SPECIAL")
        
        # Dimension over threshold but low volume
        self.assertEqual(sort(200, 10, 10, 5), "SPECIAL")
    
    def test_heavy_packages(self):
        """Test packages that are heavy (mass >= 20 kg)"""
        # Exactly at threshold
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # Over threshold but not bulky
        self.assertEqual(sort(50, 50, 50, 25), "SPECIAL")
        self.assertEqual(sort(99, 99, 99, 100), "SPECIAL")
        
        # Just under threshold
        self.assertEqual(sort(50, 50, 50, 19.99), "STANDARD")
    
    def test_rejected_packages(self):
        """Test packages that are both bulky AND heavy (REJECTED)"""
        # Bulky by dimension and heavy
        self.assertEqual(sort(150, 100, 100, 20), "REJECTED")
        self.assertEqual(sort(200, 50, 50, 30), "REJECTED")
        
        # Bulky by volume and heavy (volume must be >= 1M and mass >= 20)
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        self.assertEqual(sort(120, 120, 70, 20), "REJECTED")
        
        # Both dimension and volume thresholds exceeded, and heavy
        self.assertEqual(sort(200, 200, 200, 50), "REJECTED")
    
    def test_edge_cases(self):
        """Test boundary conditions and edge cases"""
        # Exactly at volume threshold (1,000,000 cm³) - IS bulky
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Just under volume threshold
        self.assertEqual(sort(99, 99, 100, 10), "STANDARD")
        
        # Just over volume threshold
        self.assertEqual(sort(100, 100, 100.01, 10), "SPECIAL")
        
        # Exactly at dimension threshold (150 cm) - IS bulky
        self.assertEqual(sort(150, 1, 1, 1), "SPECIAL")
        self.assertEqual(sort(1, 150, 1, 1), "SPECIAL")
        self.assertEqual(sort(1, 1, 150, 1), "SPECIAL")
        
        # Just under dimension threshold (but still standard)
        self.assertEqual(sort(149, 50, 50, 10), "STANDARD")
        
        # Exactly at mass threshold (20 kg) - IS heavy
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # Just under mass threshold
        self.assertEqual(sort(10, 10, 10, 19.99), "STANDARD")
        
        # Very small package
        self.assertEqual(sort(1, 1, 1, 0.1), "STANDARD")
        
        # Float values
        self.assertEqual(sort(99.5, 99.5, 100.5, 19.5), "STANDARD")
    
    def test_invalid_inputs(self):
        """Test that invalid inputs raise appropriate errors"""
        # Negative dimensions
        with self.assertRaises(ValueError):
            sort(-10, 10, 10, 10)
        
        with self.assertRaises(ValueError):
            sort(10, -10, 10, 10)
        
        with self.assertRaises(ValueError):
            sort(10, 10, -10, 10)
        
        # Negative mass
        with self.assertRaises(ValueError):
            sort(10, 10, 10, -10)
        
        # Zero dimensions
        with self.assertRaises(ValueError):
            sort(0, 10, 10, 10)
        
        with self.assertRaises(ValueError):
            sort(10, 0, 10, 10)
        
        with self.assertRaises(ValueError):
            sort(10, 10, 0, 10)
        
        # Zero mass
        with self.assertRaises(ValueError):
            sort(10, 10, 10, 0)
    
    def test_realistic_scenarios(self):
        """Test realistic package scenarios"""
        # Small book
        self.assertEqual(sort(20, 25, 3, 0.5), "STANDARD")
        
        # TV box
        self.assertEqual(sort(140, 80, 15, 18), "STANDARD")
        
        # Refrigerator
        self.assertEqual(sort(180, 70, 70, 80), "REJECTED")
        
        # Laptop box
        self.assertEqual(sort(50, 40, 10, 3), "STANDARD")
        
        # Furniture package (long but light)
        self.assertEqual(sort(200, 30, 30, 15), "SPECIAL")
        
        # Heavy machinery part (compact but heavy)
        self.assertEqual(sort(40, 40, 40, 25), "SPECIAL")


if __name__ == "__main__":
    # Run tests with verbose output
    unittest.main(verbosity=2)
