import socket
import oqs
from colorama import Fore, Style, init

init(autoreset=True)


def quantum_server():
    # Setup styling
    neon_blue = Fore.CYAN + Style.BRIGHT

    print(f"{neon_blue}[*] INITIALIZING QUANTUM-SAFE SERVER...")

    # 1. Initialize Kyber768
    with oqs.KeyEncapsulation("Kyber768") as kem:
        public_key = kem.generate_keypair()

        # 2. Setup Socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind(('0.0.0.0', 9999))
        server_socket.listen(1)

        print(f"{neon_blue}[*] LISTENING ON PORT 9999...")
        conn, addr = server_socket.accept()
        print(f"{Fore.GREEN}[+] CONNECTION ESTABLISHED FROM {addr}")

        # 3. Send Public Key to Client
        print(f"{neon_blue}[*] SENDING KYBER PUBLIC KEY...")
        conn.sendall(public_key)

        # 4. Receive Ciphertext from Client
        ciphertext = conn.recv(2048)
        print(f"{neon_blue}[*] CIPHERTEXT RECEIVED. DECAPSULATING...")

        # 5. Derive Shared Secret
        shared_secret = kem.decap_secret(ciphertext)

        print(f"\n{Fore.YELLOW}==========================================")
        print(f"{Fore.MAGENTA}QUANTUM CHANNEL ESTABLISHED")
        print(f"{Fore.YELLOW}SHARED SECRET (HEX): {shared_secret.hex()[:32]}...")
        print(f"==========================================\n")

        conn.close()


if __name__ == "__main__":
    quantum_server()