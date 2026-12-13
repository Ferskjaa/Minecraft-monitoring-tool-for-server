import time
from mcstatus import JavaServer
from datetime import datetime

server = JavaServer.lookup("ENTER IP HERE")
known_players = set()

while True:
    try:
        status = server.status()

        current_players = {
            p.name for p in (status.players.sample or [])
        }

        joined = current_players - known_players
        left = known_players - current_players

        for player in joined:
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[+] {player} joined the server at {timestamp}")

        for player in left:
            timestamp_left = datetime.now().strftime("%H:%M:%S")
            print(f"[-] {player} left the server at {timestamp_left}")

        known_players = current_players

    except Exception as e:
        print(f"Server offline or unreachable: {e}")

    time.sleep(10)
