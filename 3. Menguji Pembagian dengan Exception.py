import unittest

def divide(a, b):
    return a / b

class TestMathFunctions(unittest.TestCase):
    
    def test_divide(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menguji fungsi pembagian untuk memastikan exception terjadi saat pembagian dengan nol.
# Kondisi: Ketika Anda ingin memastikan bahwa kesalahan penanganan diterapkan dengan benar.