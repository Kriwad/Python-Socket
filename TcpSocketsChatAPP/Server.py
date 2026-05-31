import socket
import threading

HOST = "127.0.0.1"
PORT = 55555

#AF_INET = IPv4, SOCK_STREAM = TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST , PORT))
server.listen()
clients= []
usernames= []

def broadcast(message , sender_socket):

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
        nickname = nickname[index]
        print(f"{nickname} has left the chat")
        nickname.remove(nickname)

def handle_client(client):
    while True:
        try:
            data =client.recv(1024)#recieves the essage sent by client and braodcastes it 
            if not data:
                break 
            broadcast(data , client)
        except:
            break
    remove_client(client)

def recieve_connection():

    while True:
        client , address = server.accept()
        print(f"Client connected {address}")

        client.send("NICKNAME_REQUEST".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        if nickname in usernames:
                client.send(f"NICKNAME_TAKEN".encode('utf-8'))
        else:
            
            usernames.append(nickname)
            clients.append(client)
            client.send(f"NICKNAME_ACCEPTED".encode('utf-8'))

        print(f"User registered as {nickname}")
        broadcast(f"{nickname} has joined the chat".encode('utf-8') , client)#encoded it cause it travels through network 
        client.send("Connected to the server successfully.\n".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args= (client,))
        thread.start()

if __name__ == "__main__":
    recieve_connection()


    #bugs to be fixed : if username is incorrect and we try to type ut again it deosnt get regstered
    #ui fixes : when user eits pleas say that the user has exited