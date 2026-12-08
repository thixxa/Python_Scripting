import os

folders = input("please provide the folders names with spaces in between: ").split()

for folder in folders:
    
    try:
        files = os.listdir(folder)
    except FileNotFoundError:
        print("Please provide a valid file name, looks like the folder " + folder + " does not exist")
        break
    except PermissionError:
        print("Please provide a valid file name, looks like the folder " + folder + " is not accessible")
        break
    print(files)

    print("=== list of files in folder: " + folder + " ===")
    for file in files:
        print(file)
