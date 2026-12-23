from jsonrpclib.SimpleJSONRPCServer import SimpleJSONRPCServer

# server = jsonrpc.Server(jsonrpc.JsonRpc20, jsonrpc.TransportTcpIp(addr=("127.0.0.1", 31415), logfunc=jsonrpc.log_file("myrpc.log")))
server = SimpleJSONRPCServer(("127.0.0.1", 31415))

def echo(s):
    return s

def add_numbers(num1: int = 4, num2: int = 4) -> int:
    return num1 + num2


server.register_function(echo)
server.register_function(add_numbers)

server.serve_forever()
