import os
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        full_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(full_path, directory))
        valid_tar_dir = os.path.commonpath([full_path, target_dir])
    
        if valid_tar_dir != full_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f'Error: "{e}" is not found'