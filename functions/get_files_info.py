import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)

        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(full_path)

        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_abs):
            return f'Error: "{directory}" is not a directory'
    
        entries = sorted(os.listdir(target_abs))
        lines = []
        
        for name in entries:
            path = os.path.join(target_abs, name)
            is_dir = os.path.isdir(path)
            size = os.path.getsize(path)
            lines.append(f" - {name}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(lines)
    
    except Exception as e:
        return f"Error: {e}"



    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)