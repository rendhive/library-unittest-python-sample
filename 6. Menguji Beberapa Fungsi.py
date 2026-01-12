import unittest

def subtract(a, b):
    return a - b

class TestMathFunctions(unittest.TestCase):
    
    def test_subtract(self):
        self.assertEqual(subtract(10, 3), 7)
        self.assertEqual(subtract(5, 5), 0)
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menguji beberapa fungsi dalam satu metode pengujian.
# Kondisi: Ketika Anda ingin memastikan bahwa fungsi berperilaku benar di berbagai input.