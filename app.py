import unittest
def add(a,b):
  return a+b
def subtract(a,b):
  return a-b
def multiply(a,b):
  return a*b
class TestCalculator(unittest.TestCase):
  def test_add(self):
    self.assertEqual(add(30,30),60)
  def test_subtract(self):
    self.assertEqual(subtract(30,10),20)
  def test_multiply(self):
    self.assertEqual(multiply(6,4),24)
if __name__ == "__main__":
  print("Student Calculator Application")
  print("Addition:",add(60,20))
  
  print("Multiplication:",multiply(5,4))
  print("\n Executing Automated Tests...\n")
  unittest.main(argv=['first-arg-is-ignored'],exit=False)
