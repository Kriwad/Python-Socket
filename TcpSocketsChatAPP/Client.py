import socket 
import threading
import sys

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 55555))
print("Successfully connected to the server!")


while True:
    message = client.recv(1024).decode('utf-8')
    if message == "NICKNAME_REQUEST":
        nickname = input("Enter your username: ")
        client.send(nickname.encode('utf-8'))
    elif message == "NICKNAME_TAKEN":
        print("Nickname Taken! Please try another one.")
    elif message == message == "NICKNAME_ACCEPTED":
        print("Username Accepted! Entering chat...\n")
        break
    
def recieve_message():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if not message:
                print("\nDisconnected from the server.")
                break
            print(message)
        except:
            print("\nAn error has occurred. Exiting.")
            break
            
    client.close()
    sys.exit()
    
def send_message():
    while True:
        try: 
            user_input = input("")
            if user_input.lower() == '/exit':

                print("Exiting chat room...") 
                client.close()
                sys.exit()
                
            message = f'{nickname}: {user_input}'
            client.send(message.encode("utf-8"))
        except:
            break

recieving_thread = threading.Thread(target=recieve_message)
recieving_thread.start()

send_message()