import socket
import subprocess

SERVER_IP = "192.168.1.2"  # IP Mac в локальной сети
PORT = 9999

print("⚠️ Подключаемся к серверу...")
input("Нажмите Enter, чтобы начать...")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))
print("✅ Подключено")

while True:
    command = client.recv(8192).decode()
    if command.lower() == "exit":
        break
    try:
        output = subprocess.getoutput(command)
    except Exception as e:
        output = str(e)
    if not output:
        output = "(нет вывода)"
    client.send(output.encode())

client.close()

