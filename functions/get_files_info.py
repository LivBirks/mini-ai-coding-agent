import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        wd_abs_path = os.path.abspath(working_directory)
        target_dir_path = os.path.normpath(os.path.join(wd_abs_path, directory))
        valid_target_dir = (
            os.path.commonpath([wd_abs_path, target_dir_path]) == wd_abs_path
        )
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir_path):
            return f'Error: "{directory}" is not a directory'
        if directory != ".":
            directory_str = f'"{directory}"'
        else:
            directory_str = "current"
        full_string = f"Result for {directory_str} directory:\n"
        for item in os.listdir(target_dir_path):
            file_size = os.path.getsize(f"{target_dir_path}/{item}")
            is_dir = os.path.isdir(f"{target_dir_path}/{item}")
            full_string += f"  - {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
        return full_string
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
