import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        target_path = os.path.join(working_directory, file_path)
    
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(target_path)

        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
        parent_dir = os.path.dirname(target_abs)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        with open(target_abs, "w", encoding="utf-8") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


    except Exception as e:
        return f"Error: {e}"
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the entire file with the given content, constrained to the working directory. Creates parent directories if needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The full text content to write to the file.",
            ),
        },
    ),
)