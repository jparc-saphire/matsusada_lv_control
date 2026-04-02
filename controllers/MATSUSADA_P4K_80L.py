import socket
import yaml

def load_network_config():
    file_path = 'config/matsusada_network_config.yaml'
    with open(file_path, 'r') as file:
        config = yaml.safe_load(file)
    return config

def open_connection(config):
    host = config['host']
    port = config['port']
    init_command = config['init_command']
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    s.send(init_command.encode('ascii'))
    return s

config = load_network_config()
s = open_connection(config)

def send_command(command,socket):
    socket.send(command.encode('ascii'))
    response = socket.recv(1024)
    return response.decode().strip()

voltage_value = send_command('#0 VSET? \r', s)
current_value = send_command('#0 ISET? \r', s)
measured_voltage = send_command('#0 VGET \r', s)
measured_current = send_command('#0 IGET \r', s)
print(f"Voltage: Setting Value: {voltage_value} V , Measured Value: {measured_voltage} V")
print(f"Current: Setting Value: {current_value} A , Measured Value: {measured_current} A")
s.close()