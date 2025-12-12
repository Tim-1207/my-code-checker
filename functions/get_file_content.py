import os
from google.genai import types
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:    
        full_path = os.path.join(working_directory, file_path)
    
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(full_path)


        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_abs):
            return f'Error: File not found or is not a regular file: "{file_path}".'
    
        with open(target_abs, "r") as f:
            file_content_string = f.read(MAX_CHARS+1)
            if len(file_content_string) > MAX_CHARS:
                file_content_string = (file_content_string[:MAX_CHARS] + f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]')

            return file_content_string
        
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a file, constrained to the working directory. Returns up to a configured maximum number of characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory.",
            ),
        },
    ),
)