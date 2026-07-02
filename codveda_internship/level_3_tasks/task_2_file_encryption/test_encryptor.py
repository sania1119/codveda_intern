"""
Unit tests for the FileEncryptor class.
Python Version: 3.12+
"""

import tempfile
import unittest
from pathlib import Path
from encryptor import FileEncryptor


class TestFileEncryptor(unittest.TestCase):
    """
    Test suite verifying symmetric encryption workflows and security parameters.
    """

    def setUp(self) -> None:
        self.encryptor = FileEncryptor()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_dir_path = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_key_generation_and_loading(self) -> None:
        key_file = self.temp_dir_path / "secret.key"
        self.encryptor.generate_key(key_file)
        self.assertTrue(key_file.exists())

        key = self.encryptor.load_key(key_file)
        self.assertEqual(len(key), 44)  # Fernet key is 44 bytes in base64 encoding

    def test_invalid_key_loading(self) -> None:
        key_file = self.temp_dir_path / "invalid.key"
        key_file.write_text("not-a-valid-fernet-key-format", encoding="utf-8")

        with self.assertRaises(ValueError):
            self.encryptor.load_key(key_file)

    def test_encryption_decryption_round_trip(self) -> None:
        # Create a sample text file
        input_file = self.temp_dir_path / "raw.txt"
        secret_content = b"Top secret data for the Codveda internship!"
        input_file.write_bytes(secret_content)

        key_file = self.temp_dir_path / "secret.key"
        self.encryptor.generate_key(key_file)
        key = self.encryptor.load_key(key_file)

        # Encrypt
        enc_file = self.temp_dir_path / "encrypted.enc"
        self.encryptor.encrypt_file(input_file, enc_file, key)
        self.assertTrue(enc_file.exists())
        self.assertNotEqual(enc_file.read_bytes(), secret_content)

        # Decrypt
        dec_file = self.temp_dir_path / "decrypted.txt"
        self.encryptor.decrypt_file(enc_file, dec_file, key)
        self.assertTrue(dec_file.exists())
        self.assertEqual(dec_file.read_bytes(), secret_content)

    def test_decryption_with_wrong_key(self) -> None:
        # Setup source
        input_file = self.temp_dir_path / "raw.txt"
        input_file.write_text("Confidential information", encoding="utf-8")

        # Generate key 1 and encrypt
        key_file_1 = self.temp_dir_path / "key1.key"
        self.encryptor.generate_key(key_file_1)
        key_1 = self.encryptor.load_key(key_file_1)
        enc_file = self.temp_dir_path / "encrypted.enc"
        self.encryptor.encrypt_file(input_file, enc_file, key_1)

        # Generate key 2
        key_file_2 = self.temp_dir_path / "key2.key"
        self.encryptor.generate_key(key_file_2)
        key_2 = self.encryptor.load_key(key_file_2)

        # Attempt to decrypt key 1 output using key 2
        dec_file = self.temp_dir_path / "decrypted.txt"
        with self.assertRaises(ValueError):
            self.encryptor.decrypt_file(enc_file, dec_file, key_2)

    def test_file_not_found_errors(self) -> None:
        key_file = self.temp_dir_path / "secret.key"
        self.encryptor.generate_key(key_file)
        key = self.encryptor.load_key(key_file)

        # Encrypt non-existent file
        with self.assertRaises(FileNotFoundError):
            self.encryptor.encrypt_file("non_existent.txt", "out.enc", key)


if __name__ == "__main__":
    unittest.main()
