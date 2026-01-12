import unittest
import threading

class TestConcurrent(unittest.TestCase):
    
    def test_concurrent(self):
        value = 0

        def increment():
            nonlocal value
            for _ in range(10000):
                value += 1
        
        threads = []
        for i in range(10):
            thread = threading.Thread(target=increment)
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        self.assertEqual(value, 100000)  # Harusnya 10000 * 10

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menguji perilaku yang bersifat concurrency (multi-threading).
# Kondisi: Ketika Anda ingin memverifikasi hasil di fungsi yang memanfaatkan threading.