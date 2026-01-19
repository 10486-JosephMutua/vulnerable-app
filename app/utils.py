
import os

def ping_server(ip_address):
    # VULNERABILITY: Command Injection
    command = "ping -c 1 " + ip_address
    os.system(command)

def serialize_data(data):
    # VULNERABILITY: Insecure Deserialization
    import pickle
    return pickle.loads(data)
