import socket
import random

snakes_and_ladders = {
    16: 6,   
    47: 26,  
    49: 11,  
    56: 53,  
    62: 19,  
    64: 60,  
    87: 24,  
    93: 73,  
    95: 75,  
    98: 78,  
    
    1: 38,   
    4: 14,   
    9: 31,   
    21: 42,  
    28: 84,  
    36: 44,  
    51: 67,  
    71: 91,  
    80: 100  
}

def roll_dice():
    return random.randint(1, 6)

def move_player(position, dice_roll):
    position += dice_roll
    if position in snakes_and_ladders:
        position = snakes_and_ladders[position]  
    if position > 100:
        position -= dice_roll 
    return position

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 9999))
server_socket.listen(2)

print("Waiting for players to connect...")

conn1, addr1 = server_socket.accept()
print(f"Player 1 connected from {addr1}")
conn1.sendall("Welcome Player 1".encode())

conn2, addr2 = server_socket.accept()
print(f"Player 2 connected from {addr2}")
conn2.sendall("Welcome Player 2".encode())

positions = {1: 0, 2: 0}
turn = 1  

try:
    while True:
        dice = roll_dice()
        positions[turn] = move_player(positions[turn], dice)
        
        msg = f"Player {turn} rolled a {dice}. Moved to {positions[turn]}."
        print(msg)
        conn1.sendall(msg.encode())
        conn2.sendall(msg.encode())
        
        if positions[turn] == 100:
            win_msg = f"Player {turn} wins the game!"
            print(win_msg)
            conn1.sendall(win_msg.encode())
            conn2.sendall(win_msg.encode())
            break
        
        turn = 2 if turn == 1 else 1

except Exception as e:
    print(f"Error: {e}")
finally:
    conn1.close()
    conn2.close()
    server_socket.close()
