import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        wd_abs_path = os.path.abspath(working_directory)
        target_dir_path = os.path.normpath(os.path.join(wd_abs_path, file_path))
        valid_target_dir = (
            os.path.commonpath([wd_abs_path, target_dir_path]) == wd_abs_path
        )
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir_path]
        if args:
            command.extend(args)
        completed_process_obj = subprocess.run(
            args=command, cwd=wd_abs_path, capture_output=True, text=True, timeout=30
        )
        output_string = ""
        if completed_process_obj.returncode != 0:
            output_string += "Process exited with code X"
        if (
            completed_process_obj.stdout == None
            and completed_process_obj.stderr == None
        ):
            output_string += "No output produced"
        if completed_process_obj.stdout:
            output_string += f"STDOUT: {completed_process_obj.stdout}"
        if completed_process_obj.stderr:
            output_string += f"STDERR: {completed_process_obj.stderr}"
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "function": {
        "description": "Runs a python file with arguments, if given.",
        "name": "run_python_file",
        "parameters": {
            "properties": {
                "args": {
                    "description": "Arguments to give when running command.",
                    "items": {"type": "string"},
                    "type": "array",
                },
                "file_path": {
                    "description": "File path of the file to run, relative to the working directory",
                    "type": "string",
                },
            },
            "required": ["file_path"],
            "type": "object",
        },
    },
    "type": "function",
}
