from pathlib import Path
from datetime import datetime
import shutil

class FileManager:
    def __init__(self):
        pass
        
    def list_files(self,vault_path: Path):
        try:
            return [str(item).split("/")[-1] for item in Path.iterdir(vault_path) if item.is_file()]
        except:
            return "Something went wrong while listing files"

    def create_file(self,vault_path: Path, file_name: str):
        try:
            file_path = vault_path / file_name
            if Path.is_file(file_path):
                return f"File '{file_name}' already exists."
            else:
                Path.touch(file_path)
                conetent = input(f"Enter content for '{file_name}': ")
                Path.write_text(file_path, conetent)
                return f"File '{file_name}' created successfully."
        except Exception as e:
            return f"Something went wrong while creating the file: {e}"

    def read_file(self,vault_path : Path , file_name : str):
        try:
            file_path = vault_path/file_name
            if Path.is_file(file_path):
                return Path.read_text(file_path)
            else:
                return f"File '{file_name}' not exists."
                
        except Exception as e:
            return f'Something went wrong while reading file: {e}'

    def delete_file(self,vault_path: Path, file_name: str):
        try:
            file_path = vault_path / file_name
            if Path.is_file(file_path):
                confirm = input(f"Are you sure you want to delete the file '{file_name}'? (yes/no): ")
                if confirm.lower() != 'yes':
                    return "Deletion cancelled."
                Path.unlink(file_path)
                return f"File '{file_name}' deleted successfully."
            else:
                return f"File '{file_name}' not found."
        except Exception as e:
            return f"Something went wrong while deleting the file: {e}"

    def rename_file(self,vault_path: Path, old_name: str, new_name: str):
        try:
            old_path = vault_path / old_name
            new_path = vault_path / new_name
            if Path.is_file(old_path):
                Path.rename(old_path, new_path)
                return f"File renamed from '{old_name}' to '{new_name}' successfully."
            else:
                return f"File '{old_name}' not found."
        except Exception as e:
            return f"Something went wrong while renaming the file: {e}"

    def update_file(self,vault_path: Path, file_name: str):
        try:
            file_path = vault_path / file_name
            if Path.is_file(file_path):
                content = input(f"Enter new content for '{file_name}': ")
                with open(file_path, 'a') as file:
                    content = f"\n{content}" 
                    file.write(content)
                return f"File '{file_name}' updated successfully."
            else:
                return f"File '{file_name}' not found."
        except Exception as e:
            return f"Something went wrong while updating the file: {e}"
        
    def file_info(self,vault_path: Path, file_name: str):
        try:
            file_path = vault_path / file_name
            if Path.is_file(file_path):
                create_date = datetime.fromtimestamp(file_path.stat().st_ctime)
                update_date = datetime.fromtimestamp(file_path.stat().st_mtime)
                file_info = {
                    "Name": file_path.name,
                    "Size": f"{file_path.stat().st_size} bytes",
                    "Created": f'{create_date.strftime("%Y-%m-%d %H:%M:%S")}',
                    "Modified": f'{update_date.strftime("%Y-%m-%d %H:%M:%S")}',
                }
                return file_info
            else:
                return f"File '{file_name}' not found."
        except Exception as e:
            return f"Something went wrong while retrieving file info: {e}"
    
    def file_copy(self, vault_path: Path , destination_vault_path : Path , file_name:str , move_flag: bool = False):
        try :
            source_file_path = vault_path / file_name
            destination_file_path = destination_vault_path / file_name
            if Path.is_file(source_file_path):
                if Path.is_file(destination_file_path):
                    return f"File '{file_name}' already exists in the destination vault."
                else:
                    shutil.copy(source_file_path, destination_file_path)
                    shutil.move(source_file_path, destination_file_path) if move_flag else None
                    temp = "moved" if move_flag else "copied"
                    return f"File '{file_name}' {temp} successfully to the destination vault."
            else:
                return f"File '{file_name}' not found in the source vault."
        except Exception as e:
            return f"Something went wrong while copying the file: {e}"
    
    def file_search(self , vault_path: Path , search_str : str):
        try:
            found = []
            for file in vault_path.iterdir():
                if Path.is_file(file) and (search_str in file.name or search_str in Path.read_text(file)):
                    found.append(file.name)
            if found:
                return found
            else:
                return f"No files found containing '{search_str}' in the vault."
        except Exception as e:
            return f"Something went wrong while searching the file: {e}"
    
    def file_combine(self,vault_path: Path,*args):
        try:
            output_filename = input("Enter Outputfile name : ")
            output_filepath = vault_path / output_filename
            content = ""
            for file in args:
                file_path = vault_path / file
                if Path.is_file(file_path):
                    each_file_data = Path.read_text(file_path)
                    content += f"\n === {Path(file_path).name} === \n\n {each_file_data} \n"
                else:
                    return f'File not found {file}'
            Path.write_text(output_filepath,content)
            return f"File get combined and stored at : {Path(output_filename).name}"
        except Exception as e:
            return f"Something went wrong while combining the files: {e}"
                    
        