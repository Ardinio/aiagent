import os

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

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_directory_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_abspath, directory))
        valid_target_dir = os.path.commonpath([working_directory_abspath, target_dir]) == working_directory_abspath

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        items_list = []
        items_in_dir = os.listdir(target_dir)
        for item in items_in_dir:
            full_item_path = os.path.join(target_dir, item)
            item_size = os.path.getsize(full_item_path)
            is_item_dir = os.path.isdir(full_item_path)
            use_sentance = f"- {item}: file_size={item_size} bytes, is_dir={is_item_dir}"
            items_list.append(use_sentance)

        clean_data = "\n".join(items_list)
        return clean_data

    except Exception as e:
        return f"Error: {e}"
