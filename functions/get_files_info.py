import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        output_string = ""
        
        #Check file path valid
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        #check valid directory
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        #Update output_string with message describing the directory path
        if directory == ".":
            output_string += f"Result for current directory:\n"
        else:
            output_string += f"Result for '{directory}' directory:\n"

        #Update output string with directory contents
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            output_string += f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}\n"
        
        return output_string
    except Exception as e:
        return f"Error: get_files_info({working_directory},{directory}) failed. Exception {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema
            (
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def test():
    print(get_files_info("calculator","pkg"))

if __name__ == "__main__":
    test()