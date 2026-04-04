from returns.pipeline import flow
from returns.pointfree import bind
from returns.result import Success, Failure, Result
from connections import load_network_config, open_connection, send_command , close_connection

result = flow(
    load_network_config(),
    open_connection,
    close_connection
    )

print(result)
