import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abspath, file_path))
        valid_target_file = os.path.commonpath([working_directory_abspath, target_file]) == working_directory_abspath

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(args)

        result = subprocess.run(command, cwd=working_directory_abspath, capture_output=True, text=True, timeout=30)

        parts = []
        if result.returncode != 0:
            parts.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            parts.append("No output produced")
        else: 
            if result.stdout:
                parts.append(f"STDOUT:{result.stdout}")
            if result.stderr:
                parts.append(f"STDERR:{result.stderr}")

        joined_parts = "\n".join(parts)

        return joined_parts
    except Exception as e:
        return f"Error: executing Python file: {e}"
    