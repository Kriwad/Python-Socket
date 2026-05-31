import socket
import threading

HOST = "127.0.0.1"
PORT = 55555

#AF_INET = IPv4, SOCK_STREAM = TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST , PORT))
server.listen()
client , address = server.accept()
