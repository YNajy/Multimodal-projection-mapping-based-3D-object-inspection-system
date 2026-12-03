"""Sends inspection commands to the projection application over UDP."""

import socket

from config import UDP_HOST, UDP_PORT

_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
_server_address = (UDP_HOST, UDP_PORT)


def send_command(command):
    _sock.sendto(command.encode(), _server_address)
    print("Sent:", command)
