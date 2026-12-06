# Application

A Python networking application demonstrating TCP socket communication, multithreading, byte encoding/decoding, and exception handling.

# Structure
- `server.py`: Listens for incoming TCP connections on `127.0.0.1:5050` and spawns a separate thread to handle each client concurrently.
- `client.py`: Connects to the server, sends user messages, and displays server responses until the user enters `quit`.

# How to
1. Open **Terminal 1** and start the server:
   ```bash
   python server.py
   ```
2. Open **Terminal 2** and start the first client:
   ```bash
   python client.py
   ```
3. Open **Terminal 3** and start a second client:
   ```bash
   python client.py
   ```
4. Type messages in either client terminal to verify concurrent responses. Type `quit` to disconnect a client cleanly.
