from pathlib import Path 
import shutil

Root = Path("task/file_cabinate")

def setup_vault():
    if Path(Root).exists():
        return None
    else:
        Path.mkdir(Root)
        return "Vault Setup Okay"

def create_vaults(name:str):
    try:
        vault_path = Root/name
        Path.mkdir(vault_path)
        return f"Create Done {name}"
    except:
        return "Dir alredy exist"

def list_vaults():
    try:
        return [str(item).split("/")[-1] for item in Path.iterdir(Root) if item.is_dir()]
    except:
        return "Something went wrong while listing"
    
def del_vault(name:str):
    try:
        valute_path = Root/name
        if Path.is_dir(valute_path):
            confirm = input(f"Are you sure you want to delete the vault '{name}'? (yes/no): ")
            if confirm.lower() != 'yes':
                return "Deletion cancelled."
            shutil.rmtree(valute_path)
            return f"Delete Done {name}"
        else:
            return f"Directory NOT Found with name {name}"
    except Exception as e:
        return f"Something went wrong while delete {e}"

def rename(old:str , new:str):
    try:
        old_path = Root/old
        new_path = Root/new
        if Path.is_dir(old_path):
            Path.rename(old_path , new_path)
            return f"Rename Done {old} to {new}"
        else:
            return f"Directory NOT Found with name {old}"
    except:
        return "Something went wrong while rename"
    

def open_vault(name:str):
    try:
        valute_path = Root/name
        if Path.is_dir(valute_path):
           return valute_path
        else:
            return f"Valute with {name} is not exist" 
    except:
        return "Something went wrong while delete"
            

def vault_path(name:str):
    try:
        valute_path = Root/name
        if Path.is_dir(valute_path):
           return valute_path
        else:
            return f"Valute with {name} is not exist"
    except:
        return "Something went wrong while finishing vault path"
    

# print(setup_vault())
# print(create_vaults("Personal"))
# print(create_vaults("Study"))
# print(list_vaults())
# print(del_vault("Bhavik"))
# print(open_vault("Study"))
# print(rename("Study" , "Study1"))
# print(rename("Study1" , "Study"))