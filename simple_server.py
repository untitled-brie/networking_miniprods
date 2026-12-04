import socket

# obtain socket from OS
s = socket.socket()

# bind to a port for listening
HOST = ""
PORT = 6767
s.bind((HOST, PORT))
print("binded to port " + str(PORT))

# set the socket to listen for incoming connections
s.listen(5)
print("server is listening...")

# accept pending connection loop
while True:
    client_soc, client_addr = s.accept()
    print("connection from " + str(client_addr))

    # sending message to client encoded in bytes
    client_soc.send("thanks for connecting\n".encode())

    # close the connection to the client socket
    client_soc.close()
    print("breaking the connection!")
    break



