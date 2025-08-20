from socket import * 

host = gethostname()
port = 8088

print(f'Host: {host}, Port: {port}')

server = socket(AF_INET, SOCK_STREAM)
server.bind((host, port))
server.listen(2)

while 1:
    con, adr = server.accept()
    while 1:
        msg = con.recv(2048)
        print(msg.decode())
