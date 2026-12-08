import sys

def update_server_conf(file_path, update_key, update_value):
    with open(file_path, 'r') as file:
        lines = file.readlines()    # Read all lines from the file

    with open(file_path, 'w') as file:
        for line in lines:
            if update_key in line:
                file.write(update_key + "=" + update_value + "\n")  # Update the line with the new value
            else:
                file.write(line)  # Write the original line back to the file



#update_server_conf('F:/DevOps/Learning/Python_Scripting/server.conf', "MAX_CONNECTIONS", 1000) 

update_server_conf('F:/DevOps/Learning/Python_Scripting/server.conf', sys.argv[1], sys.argv[2]) 


