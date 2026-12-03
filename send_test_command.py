import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ("127.0.0.1", 5052)

command = input("Enter command (ROTATE / ZOOM / RESET): ").upper()
sock.sendto(command.encode(), server_address)

print("Sent:", command)