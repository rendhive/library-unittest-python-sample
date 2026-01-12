import unittest
from unittest.mock import patch

def fetch_data():
    # Mengambil data dari sumber daya luar (misalnya API)
    return "Data Original"

class TestFetchData(unittest.TestCase):
    
    @patch('__main__.fetch_data')
    def test_fetch_data(self, mock_fetch):
        mock_fetch.return_value = "Data Palsu"
        self.assertEqual(fetch_data(), "Data Palsu")
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menggunakan mock untuk menguji fungsi yang berinteraksi dengan sumber daya luar.
# Kondisi: Ketika Anda ingin menghindari panggilan ke API atau sumber daya eksternal.