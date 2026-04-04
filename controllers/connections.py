import socket
import yaml
from returns.result import Result, Success, Failure

def load_network_config() -> Result[dict, Exception]:
    file_path = 'config/matsusada_network_config.yaml'
    with open(file_path, 'r') as file:
        config = yaml.safe_load(file)
    if config is None:
        return Failure(ValueError("Failed to load network configuration."))
    return Success(config)

def open_connection(yaml_config : Result[dict, Exception]) -> Result[socket.socket, Exception]:
    if isinstance(yaml_config, Failure):
        return Failure(yaml_config.failure())
    config = yaml_config.unwrap().get('lv_module')
    if config is None:
        return Failure(ValueError("LV module configuration is missing in the YAML file."))
    host = config['host']
    if host is None:
        return Failure(ValueError("Host is not defined in the configuration."))
    port = config['port']
    if port is None:
        return Failure(ValueError("Port is not defined in the configuration."))
    init_command = config['init_command']
    if init_command is None:
        return Failure(ValueError("Initialization command is not defined in the configuration."))

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    s.send(init_command.encode('ascii'))
    if s is None:
        return Failure(ValueError("Failed to establish a connection."))
    
    print(f"Connection established to {host}:{port}")
    return Success(s)

def send_command(command,socket):
    socket.send(command.encode('ascii'))
    response = socket.recv(1024)
    return response.decode().strip()