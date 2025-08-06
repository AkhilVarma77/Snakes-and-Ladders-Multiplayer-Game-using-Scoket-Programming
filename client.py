import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
SERVER_IP = input("Enter the server IP: ")  
SERVER_PORT = 9999

try:
    client_socket.connect((SERVER_IP, SERVER_PORT))
    print("Connected to the server.")
    
    msg = client_socket.recv(1024).decode()
    print(msg) 
    
    while True:
        data = client_socket.recv(1024).decode()
        print(data)
        
        if "wins the game" in data:  
            break

except Exception as e:
    print(f"Error: {e}")
finally:
    client_socket.close()
    print("Disconnected from the server.")
