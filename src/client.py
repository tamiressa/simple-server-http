from socket import *

host = gethostname()
port = 8088

client = socket(AF_INET, SOCK_STREAM)

client.connect((host, port))

while 1:
    msg = input("Escreva a mensagem: ")
    client.send(msg.encode())