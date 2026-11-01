import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_abs_path = os.path.abspath(working_directory)
    target_dir_path = os.path.join(working_abs_path, directory)
    target_dir_norm = os.path.normpath(target_dir_path)

    is_valid_target_dir = os.path.commonpath([working_abs_path, target_dir_norm]) == working_abs_path

    print(f"Results for '{directory}' directory:")
    if not is_valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir_norm):
        return f'Error: "{directory}" is not a directory'

    dir_summary: list[str] = []
    dir_items = os.scandir(target_dir_norm)
    for item in dir_items:
        item_name = item.name
        item_size = item.stat().st_size  # bytes
        item_is_dir = item.is_dir()
        info = f"- {item_name}: file_size={item_size} bytes, is_dir={item_is_dir}"
        dir_summary.append(info)
    return "\n".join(dir_summary)
    # return f'Success: "{directory}" is within the working directory'
