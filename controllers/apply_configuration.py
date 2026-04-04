from returns.pipeline import flow
from returns.result import Success
from connections import load_network_config, open_connection, send_command

assert flow(
    load_network_config(),
    #lambda configs: map(print(configs.unwarp()), configs),
    lambda configs: map(open_connection, configs),
) == True
