server_config = {       # dictionary of dictionaries to store server configurations
    'server1': {'ip': '192.168.1.1', 'port': 8080, 'status': 'active'},
    'server2': {'ip': '192.168.1.2', 'port': 8081, 'status': 'inactive'},
    'server3': {'ip': '192.168.1.3', 'port': 8082, 'status': 'active'}
}

# Accessing values in the nested dictionary
print(server_config['server1']['ip'])  # Output: 192.168.1
print(server_config['server2']['status'])  # Output: inactive
print(server_config['server3']['port'])  # Output: 8082

def get_server_status(server_name):
    return server_config.get(server_name, {}).get('status', 'Server not found')

print(get_server_status('server1'))  # Output: active
print(get_server_status('server4'))  # Output: Server not found