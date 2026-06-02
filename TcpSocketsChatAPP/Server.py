import socket
import threading

HOST = "127.0.0.1"
PORT = 55555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = []

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                remove_client(client)

def remove_client(client):
    if client in clients:
        index = clients.index(client)
        clients.remove(client)
        client.close()
        
        if index < len(usernames):
            nickname = usernames[index]
            usernames.remove(nickname)
            print(f"{nickname} has disconnected.")
            
            broadcast(f"\n{nickname} has left the chat.".encode('utf-8'), None)

def handle_client(client):
    nickname = ""

    while True:
        try:
            client.send("NICKNAME_REQUEST".encode('utf-8'))
            nickname = client.recv(1024).decode('utf-8')
            
            if not nickname:
                client.close()
                return

            if nickname in usernames:
                client.send("NICKNAME_TAKEN".encode('utf-8'))
            else:
                usernames.append(nickname)
                clients.append(client)
                client.send("NICKNAME_ACCEPTED".encode('utf-8'))
                print(f"User registered as: {nickname}")
                break 
        except:
            client.close()
            return

    
    broadcast(f"{nickname} has joined the chat!".encode('utf-8'), client)
    client.send("Connected to the server successfully.\n".encode('utf-8'))

    
    while True:
        try:
            data = client.recv(1024)
            if not data:
                break 
            broadcast(data, client)
        except:
            break
            
    remove_client(client)

def recieve_connection():
    print(f"Server is running and listening on {HOST}:{PORT}...")
    while True:
        
        client, address = server.accept()
        print(f"Client connected from {address}")

        
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == "__main__":
    recieve_connection()