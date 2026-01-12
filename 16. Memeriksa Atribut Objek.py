import unittest

class Person:
    def __init__(self, name):
        self.name = name

class TestPerson(unittest.TestCase):
    
    def test_person_name(self):
        person = Person("John")
        self.assertEqual(person.name, "John")

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menguji bahwa atribut objek memiliki nilai yang benar.
# Kondisi: Ketika Anda ingin memverifikasi bahwa objek telah diinisialisasi dengan benar.