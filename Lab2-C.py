from socket import *
import time

serverName = '127.0.0.1' # 'localhost'
serverPort = 12000

# For Creating UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM)
# For Setting 1 Sec timeout
clientSocket.settimeout(1)

# For sending 10 ping messages
for i in range(1, 11):
    message = f"Ping {i} {time.time()}".encode()

    try:
        start = time.perf_counter()

        # Sending ping messages to server
        clientSocket.sendto(message, (serverName, serverPort))

        # Waiting for reply
        modifiedMessage, serverAddress = clientSocket.recvfrom(1024)

        end = time.perf_counter()

        # To calculate RTT
        rtt = end - start

        print(f"Reply from {serverAddress}: {modifiedMessage.decode()} RTT = {rtt:.6f} seconds")

    except timeout:
        # For reply taken greater than 1 second, the below output is printed
        print("Request timed out")

clientSocket.close()
