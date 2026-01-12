import unittest

def validate_age(age):
    if age < 0:
        raise ValueError("Usia tidak dapat negatif.")
    return True

class TestFormValidation(unittest.TestCase):
    
    def test_valid_age(self):
        self.assertTrue(validate_age(25))

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            validate_age(-1)

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menguji fungsi validasi untuk memastikan fungsionalitas berjalan dengan baik.
# Kondisi: Ketika Anda ingin memvalidasi input seperti usia dari data pengguna.