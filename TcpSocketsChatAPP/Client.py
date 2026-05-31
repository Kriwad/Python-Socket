import socket 
import threading
import sys

client = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
client.connect(("127.0.0.1" , 55555))

print("Sucesslfully connected to the serveer ")
nickname = input("Enter your username ")
while True:
    message = client.recv(1024).decode('utf-8')
    if message == "NICKNAME_REQUEST":
        client.send(nickname.encode('utf-8'))
    elif message == "NICKNAME_TAKEN":
        print("Nickname Taken")
        nickname = input("Enter your username ")
        client.send(nickname.encode('utf-8'))
    elif message == "NICKNAME_ACCEPTED":
        print("Username Accepted")
        break
    
def recieve_message():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            print(message)
        except:
            print("An error has occured")
            client.close()
            break
    
def send_message():
    while True:
        try: 
            user_input  = input("")
            if user_input.lower()=='/exit':
                client.close()
                sys.exit()
            message = f'{nickname}: {user_input}'
            client.send(message.encode("utf-8"))
        except:
            break
recieving_thread= threading.Thread(target=recieve_message)
recieving_thread.start()

send_message()