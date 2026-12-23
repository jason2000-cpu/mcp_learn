import jsonrpclib

server = jsonrpclib.ServerProxy("http://127.0.0.1:31415")

# calling a remote-procedure (with positional parameters)
result = server.echo("hello world! Happy to see this work!")

print(f"Echo Result :: {result}")

# calling a remote-procedure (with named/keyword parameters)
num_total = server.add_numbers(num1=10, num2=5)

print(f"Numbers Addition Result :: {num_total}")
