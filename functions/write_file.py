import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        wd_abs_path = os.path.abspath(working_directory)
        target_dir_path = os.path.normpath(os.path.join(wd_abs_path, file_path))
        valid_target_dir = (
            os.path.commonpath([wd_abs_path, target_dir_path]) == wd_abs_path
        )
        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        extra_levels = file_path.split("/")
        if len(extra_levels) > 1:
            extra_levels.pop()
            extra_levels = "/".join(extra_levels)
            os.makedirs(extra_levels, exist_ok=True)
        with open(target_dir_path, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"


schema_write_file = {
    "function": {
        "description": "Writes content to a file.",
        "name": "write_file",
        "parameters": {
            "properties": {
                "content": {
                    "description": "Content to write to the file.",
                    "type": "string",
                },
                "file_path": {
                    "description": "File path of the file to write to, relative to the working directory",
                    "type": "string",
                },
            },
            "required": ["content", "file_path"],
            "type": "object",
        },
    },
    "type": "function",
}
