import socket

# create a socket object using IPv4 and TCP
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# computer and its port to DNS query and connect to
host_name = "www.google.com"
port = 80

# connect client socket to google IP
s.connect((host_name, port))
print("connected to google")

# closing the connection
s.close()