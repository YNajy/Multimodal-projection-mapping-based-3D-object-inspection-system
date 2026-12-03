from udp_client import send_command

command = input("Enter command (ROTATE / ZOOM / RESET): ").upper()
send_command(command)
