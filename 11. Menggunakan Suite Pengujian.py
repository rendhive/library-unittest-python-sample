import unittest

def multiply(a, b):
    return a * b

class TestMathFunctions(unittest.TestCase):
    
    def test_multiply(self):
        self.assertEqual(multiply(3, 3), 9)
        
def suite():
    suite = unittest.TestSuite()
    suite.addTest(TestMathFunctions('test_multiply'))
    return suite

# Menjalankan suite pengujian
if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(suite())
# Fungsi: Membuat suite pengujian untuk mengelompokkan dan menjalankan beberapa tes.
# Kondisi: Ketika Anda ingin mengelompokkan kasus pengujian yang berbeda untuk eksekusi.