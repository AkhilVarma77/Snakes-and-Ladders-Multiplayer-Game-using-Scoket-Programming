# 🐍🎲 Snakes and Ladders - Multiplayer Game (Socket Programming)

This project is a **2-player Snakes and Ladders game** built using **Python's socket programming**. It runs entirely in the terminal. One script acts as the **server** (handling game logic), while others act as **clients** (players).

---

## 📂 Files

- `server.py` → The server-side code to host the game and handle turns.
- `client.py` → The client-side code that connects to the server and displays game updates.

---

## 📋 How the Game Works

- The server waits for **two players** to connect.
- Each player takes turns automatically.
- A dice is rolled (1–6) and players move forward.
- If a player lands on a snake 🐍, they slide down.
- If a player lands on a ladder 🪜, they climb up.
- First player to reach exactly **100** wins.

---

## 🛠️ Requirements

✅ Python 3.x  
❌ No external libraries needed

---

## ▶️ How to Run the Game

### 1️⃣ Start the Server

Open a terminal and run:
python server.py

This will:

Start the game on IP 0.0.0.0 and port 9999

Wait for 2 players to join

2️⃣ Connect as Clients

Open two more terminals (or two different machines on the same network) and run in each:
python client.py

You'll be prompted to enter the server IP address:
Enter the server IP:

If you're running everything on the same machine, enter:
127.0.0.1

Otherwise, enter the IP address of the server machine.

Once both players connect, the game starts automatically.

🔄 Game Loop Example (Client Output)
Connected to the server.
Welcome Player 1
Player 1 rolled a 5. Moved to 5.
Player 2 rolled a 6. Moved to 6.
Player 1 rolled a 3. Moved to 8.
Player 2 rolled a 2. Moved to 31. (Climbed a ladder!)
...
Player 2 wins the game!
Disconnected from the server.

🧠 Game Logic (Inside server.py)
Snakes and ladders are defined in a dictionary:

snakes_and_ladders = {
    16: 6, 47: 26, 49: 11, 62: 19, 98: 78,  # Snakes
    1: 38, 4: 14, 9: 31, 28: 84, 80: 100    # Ladders
}
Dice is rolled randomly using:

random.randint(1, 6)
The player's position updates accordingly.

The server sends updates to both players.

⚙️ Change Port or IP (Optional)
By default, the server uses:

server_socket.bind(("0.0.0.0", 9999))
You can change the port in both server.py and client.py if needed.

✅ Features
✔ Two-player turn-based play

✔ Dice rolling and movement logic

✔ Snakes and Ladders behavior

✔ Server controls the game logic

✔ Real-time updates for both players

✔ Terminal-based multiplayer interaction

📌 Notes
Both clients must stay connected; if any disconnects, the game will stop.

The game runs entirely in the terminal/command line.

This project is great for learning sockets, multithreading (optional extension), and basic game design in Python.

👨‍💻 Developed For
Educational purposes – to demonstrate Python socket programming and simple multiplayer game logic.

🏁 Future Improvements (Optional Ideas)
Add GUI using Tkinter or PyGame

Support for more players

Implement chat during the game

Improve visuals with board printing
