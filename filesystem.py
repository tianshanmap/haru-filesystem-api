import json
import os
import datetime
import tarfile
import shutil

class TianshanFile:
    def __init__(self, parent,path,name,kind,size,modified_date):
        self.parent = parent
        self.path = path
        self.name = name
        self.kind = kind
        self.size = size
        self.modified_date = modified_date
    def toJson(self):
        return json.dumps(self.__dict__)


def to_json(tianshanFile):
    return tianshanFile.__dict__


def get_file_modification_time(filepath):
    """
    Returns the last modification time of a file as a datetime object.
    """
    try:
        timestamp = os.path.getmtime(filepath)
        return datetime.datetime.fromtimestamp(timestamp)
    except FileNotFoundError:
        return None

def get_file_size(full_path):
    """
    Returns the last modification time of a file as a datetime object.
    """
    try:
        file_size = os.path.getsize(full_path)
        return file_size
    except Exception:
        return 0

def get_folder(directory_path):
    folders = []
    # Get a list of all entries (files and directories)
    all_entries = os.listdir(directory_path)

    for entry in all_entries:
        full_path = os.path.join(directory_path, entry)
        kind = os.path.isdir(full_path)
        if kind == True:
            folder = TianshanFile(directory_path,full_path,entry,"directory",0,"")
            folders.append(folder)
        else:
            file_size = get_file_size(full_path)
            modified_date = get_file_modification_time(full_path)
            folder = TianshanFile(directory_path,full_path,entry,"file",file_size,"")
            folders.append(folder)

    return json.dumps(folders,default=to_json)

def compress_folder_to_tar_gz(source_folder_path, output_archive_path):
    """
    Compresses a specified folder into a .tar.gz archive.

    Args:
        source_folder_path (str): The path to the folder to be compressed.
        output_archive_path (str): The desired path and filename for the output .tar.gz archive.
    """
    try:
        with tarfile.open(output_archive_path, "w:gz") as tar:
            # Add the entire folder to the archive.
            # arcname specifies the name of the folder inside the archive.
            # If you want to avoid including the parent directory in the archive,
            # you can set arcname to os.path.basename(source_folder_path) or just '.'
            # For example, to archive the contents of 'my_folder' directly,
            # you could use: tar.add(source_folder_path, arcname=os.path.basename(source_folder_path))
            tar.add(source_folder_path, arcname=os.path.basename(source_folder_path))
        print(f"Folder '{source_folder_path}' successfully compressed to '{output_archive_path}'")
    except Exception as e:
        print(f"Error compressing folder: {e}")

def copyFile(name,target):
    if not os.path.exists(target):
        os.mkdir(target)
    if os.path.isfile(name):
        shutil.copy(name, target)
    else:
        shutil.copytree(name, target)

def moveFile(name,target):
    if not os.path.exists(target):
        os.mkdir(target)
    shutil.move(name, target)
