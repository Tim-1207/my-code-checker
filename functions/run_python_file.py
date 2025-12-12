import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)

        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(full_path)

        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.exists(target_abs):
            return f'Error: File "{file_path}" not found.'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        cmd = ["python", target_abs] + args
        completed = subprocess.run(
            cmd, 
            cwd=wd_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )

        parts = []

        if completed.stdout:
            parts.append("STDOUT:\n" + completed.stdout)

        if completed.stderr: 
            parts.append("STDERR:\n" + completed.stderr)
        
        if completed.returncode != 0:
            parts.append(f"Process exited with code {completed.returncode}")

        if not parts: 
            return "No output produced"

        return "\n".join(parts)



    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory with optional command line arguments. Captures stdout/stderr and returns a formatted result string.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional command line arguments to pass to the Python program.",
            ),
        },
    ),
)
