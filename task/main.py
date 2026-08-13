import vaults
from file_manager import FileManager

def menu():
    vaults.setup_vault()
    print("=== FILE CABINET ===")
    print("1. Create Vault")
    print("2. Open Vault")
    print("3. Delete Vault")
    print("4. List Vaults")
    print("5. Rename Vaults")
    print("6. Exit")
    
def create_vault():
    name = input("Enter Valut Name : ")
    if "/" in name or "\\" in name:
        return "Not valid name."
    return print(vaults.create_vaults(name.strip()))

def list_vaults():
    vaults_list = vaults.list_vaults()
    for i,name in enumerate(vaults_list):
        print(f"{i+1}. {name}")

def delete_vault():
    name = input("Enter Valut Name : ")
    print(vaults.del_vault(name.strip()))

def rename_vault():
    old_name = input("Enter Old Valut Name : ")
    new_name = input("Enter New Valut Name : ")
    print(vaults.rename(old_name.strip() , new_name.strip()))

def open_vault():
    name = input("Enter Valut Name : ")
    vault_path = vaults.open_vault(name.strip())
    if isinstance(vault_path, str):
        print(vault_path)
    else:
        current_vault_shell(name.strip())

def current_vault_shell(vault_name):
    print(f"Current Vault : {vault_name}")
    while True:
        command = input(f"{vault_name}> ")
        file_manager = FileManager()
        if command.lower() == "exit":
            break
        elif command == 'ls':
            files = file_manager.list_files(vaults.open_vault(vault_name))
            for i, file in enumerate(files):
                print(f"{i+1}. {file}")
        elif command.startswith("create "):
            file_name = command.split(" ", 1)[1]
            print(file_manager.create_file(vaults.open_vault(vault_name), file_name))
        elif command.startswith("read "):
            file_name = command.split(" ", 1)[1]
            print(f"===={file_name}====")
            print(f'\n\n {file_manager.read_file(vaults.open_vault(vault_name),file_name)}')
        elif command.startswith("delete "):
            file_name = command.split(" ", 1)[1]
            print(file_manager.delete_file(vaults.open_vault(vault_name), file_name))
        elif command.startswith("rename "):
            parts = command.split(" ", 2)
            old_name, new_name = parts[1], parts[2]
            print(file_manager.rename_file(vaults.open_vault(vault_name), old_name, new_name))
        elif command.startswith("update "):
            file_name = command.split(" ", 1)[1]
            print(file_manager.update_file(vaults.open_vault(vault_name), file_name))
        elif command.startswith("info "):
            file_name = command.split(" ", 1)[1]
            print(file_manager.file_info(vaults.open_vault(vault_name), file_name))
        elif command.startswith("copy "):
            destination = input("Enter Where To Copy : ")
            destination_path = vaults.vault_path(destination.strip())
            file_name = command.split(" ", 1)[1]
            print(file_manager.file_copy(vaults.open_vault(vault_name), destination_path, file_name))
        elif command.startswith("move "):
            destination = input("Enter Where To Move : ")
            destination_path = vaults.vault_path(destination.strip())
            file_name = command.split(" ", 1)[1]
            print(file_manager.file_copy(vaults.open_vault(vault_name), destination_path, file_name , move_flag=True))
        elif command.startswith("search "):
            search_term = command.split(" ", 1)[1]
            founds = file_manager.file_search(vaults.open_vault(vault_name) , search_term)
            if isinstance(founds,str):
                print(founds)
            else:
                print("== Found == \n")
                for i, file in enumerate(founds):
                    print(f"{i+1}. {file}")
        elif command.startswith("combine "):
            files = command.split(" ") 
            print(f"Combining files : {files}")
            print(file_manager.file_combine(vaults.open_vault(vault_name), *files[1:]))
            
        elif command.lower() == "help":
            print("Available commands:")
            print("ls - List files in the vault")
            print("create <file_name> - Create a new file")
            print("read <file_name> - Read the contents of a file")
            print("delete <file_name> - Delete a file")
            print("update <file_name> - Update a file")
            print("copy <file_name> - Copy a file to vault")
            print("move <file_name> - Move a file to vault")
            print("search <search_term> - Search in vault")
            print("exit - Exit the vault shell")
        

def main():
    while True:
        menu()
        choice = input("Enter your choice: ")
        if choice == '1':
            create_vault()
        elif choice == '2':
            open_vault()
        elif choice == '3':
            delete_vault()
        elif choice == '4':
            list_vaults()
        elif choice == '5':
            rename_vault()
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()