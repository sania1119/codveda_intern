"""
Module: encryptor.py
Description: A production-quality, PEP 8 compliant Symmetric File Encryption Tool.
Uses cryptography's Fernet module (AES-128 in CBC mode with HMAC-SHA256).
Provides key generation, text file encryption/decryption, and exception safety.
Python Version: 3.12+
"""

from pathlib import Path
import sys
from cryptography.fernet import Fernet, InvalidToken


class FileEncryptor:
    """
    Handles key management and cryptographic file operations using AES-128 Fernet tokens.
    """

    @staticmethod
    def generate_key(output_path: str | Path) -> None:
        """
        Generate a random Fernet key and save it to a file.
        """
        key = Fernet.generate_key()
        path = Path(output_path)
        try:
            with open(path, "wb") as key_file:
                key_file.write(key)
        except PermissionError as e:
            raise PermissionError(f"Permission denied: Unable to write key to '{path}'.") from e
        except Exception as e:
            raise IOError(f"Failed to save key file: {e}") from e

    @staticmethod
    def load_key(key_path: str | Path) -> bytes:
        """
        Load a key from a key file path.
        """
        path = Path(key_path)
        if not path.exists():
            raise FileNotFoundError(f"Key file not found at '{path}'.")
        
        try:
            with open(path, "rb") as key_file:
                key = key_file.read().strip()
                # Verify key is valid Fernet key length/format
                Fernet(key)
                return key
        except ValueError as e:
            raise ValueError("Invalid key format: The loaded file is not a valid 32-byte urlsafe base64-encoded key.") from e
        except PermissionError as e:
            raise PermissionError(f"Permission denied: Unable to read key from '{path}'.") from e

    def encrypt_file(self, input_path: str | Path, output_path: str | Path, key: bytes) -> None:
        """
        Encrypts a file's binary contents using the provided key.
        """
        in_path = Path(input_path)
        out_path = Path(output_path)

        if not in_path.exists():
            raise FileNotFoundError(f"Input file not found at '{in_path}'.")
        if in_path.is_dir():
            raise IsADirectoryError("Input path must be a file, not a directory.")

        try:
            with open(in_path, "rb") as file:
                data = file.read()

            fernet = Fernet(key)
            encrypted_data = fernet.encrypt(data)

            with open(out_path, "wb") as file:
                file.write(encrypted_data)
        except PermissionError as e:
            raise PermissionError(f"Permission denied when writing output file: {e}") from e
        except Exception as e:
            raise IOError(f"Encryption failed: {e}") from e

    def decrypt_file(self, input_path: str | Path, output_path: str | Path, key: bytes) -> None:
        """
        Decrypts an encrypted file's binary contents using the provided key.
        """
        in_path = Path(input_path)
        out_path = Path(output_path)

        if not in_path.exists():
            raise FileNotFoundError(f"Input file not found at '{in_path}'.")
        if in_path.is_dir():
            raise IsADirectoryError("Input path must be a file, not a directory.")

        try:
            with open(in_path, "rb") as file:
                encrypted_data = file.read()

            fernet = Fernet(key)
            decrypted_data = fernet.decrypt(encrypted_data)

            with open(out_path, "wb") as file:
                file.write(decrypted_data)
        except InvalidToken as e:
            raise ValueError(
                "Decryption failed: Invalid key, corrupted file, or modified ciphertext."
            ) from e
        except PermissionError as e:
            raise PermissionError(f"Permission denied when writing output file: {e}") from e
        except Exception as e:
            raise IOError(f"Decryption failed: {e}") from e


class FileEncryptorCLI:
    """
    CLI boundary class to guide file selection, key generation, and crypto menus.
    """

    def __init__(self) -> None:
        self.encryptor = FileEncryptor()

    def display_menu(self) -> None:
        print("\n" + "=" * 50)
        print("          CODVEDA SECURE FILE CRYPTO            ")
        print("=" * 50)
        print("1. Generate New Secret Key (.key)")
        print("2. Encrypt a Text File")
        print("3. Decrypt an Encrypted File")
        print("4. Exit")
        print("=" * 50)

    def run(self) -> None:
        """Run the CLI interactive loop."""
        while True:
            self.display_menu()
            choice = input("Enter choice (1-4): ").strip()

            if choice == "4":
                print("Exiting Cryptographic Manager. Stay secure!")
                break

            try:
                match choice:
                    case "1":
                        key_path = input("Enter file path to save new key (e.g. secret.key): ").strip()
                        if not key_path:
                            print("Error: Save path cannot be empty.")
                            continue
                        self.encryptor.generate_key(key_path)
                        print(f"[SUCCESS] Key generated and saved to '{key_path}'. Keep this file secure!")
                    
                    case "2":
                        input_file = input("Enter path to text file to encrypt (e.g. data.txt): ").strip()
                        output_file = input("Enter path to save encrypted file (e.g. data.enc): ").strip()
                        key_file = input("Enter path to the key file (e.g. secret.key): ").strip()

                        if not (input_file and output_file and key_file):
                            print("Error: All fields are required.")
                            continue

                        key = self.encryptor.load_key(key_file)
                        self.encryptor.encrypt_file(input_file, output_file, key)
                        print(f"[SUCCESS] File encrypted and saved to '{output_file}'.")

                    case "3":
                        input_file = input("Enter path to encrypted file to decrypt (e.g. data.enc): ").strip()
                        output_file = input("Enter path to save decrypted file (e.g. data_dec.txt): ").strip()
                        key_file = input("Enter path to the key file (e.g. secret.key): ").strip()

                        if not (input_file and output_file and key_file):
                            print("Error: All fields are required.")
                            continue

                        key = self.encryptor.load_key(key_file)
                        self.encryptor.decrypt_file(input_file, output_file, key)
                        print(f"[SUCCESS] File decrypted and saved to '{output_file}'.")

                    case _:
                        print("Invalid option! Select a choice between 1 and 4.")

            except (FileNotFoundError, IsADirectoryError, ValueError, PermissionError, IOError) as e:
                print(f"\nOperation Failed: {e}")
            except Exception as e:
                print(f"\nAn unexpected system error occurred: {e}")


def main() -> None:
    """Application entry point."""
    try:
        cli = FileEncryptorCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nCrypto tool closed. Exiting.")
        sys.exit(0)


if __name__ == "__main__":
    main()
