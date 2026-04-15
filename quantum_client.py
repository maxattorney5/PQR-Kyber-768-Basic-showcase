import socket
import oqs
from colorama import Fore, Style, init

init(autoreset=True)


def quantum_client():
    neon_blue = Fore.CYAN + Style.BRIGHT

    print(f"{neon_blue}[*] ATTEMPTING TO CONNECT TO SECURE SERVER...")

    # 1. Connect to Server
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 9999))  # Change to Server IP if across VMs

    # 2. Receive the Public Key
    public_key = client_socket.recv(2048)
    print(f"{neon_blue}[+] PUBLIC KEY RECEIVED")

    # 3. Encapsulate Secret using Kyber
    with oqs.KeyEncapsulation("Kyber768") as kem:
        ciphertext, shared_secret = kem.encap_secret(public_key)

        # 4. Send Ciphertext back to Server
        print(f"{neon_blue}[*] SENDING ENCAPSULATED CIPHERTEXT...")
        client_socket.sendall(ciphertext)

        print(f"\n{Fore.YELLOW}==========================================")
        print(f"{Fore.MAGENTA}QUANTUM CHANNEL ESTABLISHED")
        print(f"{Fore.YELLOW}SHARED SECRET (HEX): {shared_secret.hex()[:32]}...")
        print(f"==========================================\n")

    client_socket.close()


if __name__ == "__main__":
    quantum_client()