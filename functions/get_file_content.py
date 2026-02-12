import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(working_dir_abs, file_path))
        output_string = ""
        
        #Check file path valid
        valid_target = os.path.commonpath([working_dir_abs, target]) == working_dir_abs
        
        #check valid file
        if not valid_target:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        #open file and output its contents
        with open(target, "r") as f:
            output_string = f.read(MAX_CHARS)
            if f.read(1):        
                # After reading the first MAX_CHARS...
                output_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return output_string
    except Exception as e:
        return f"Error: get_file_content({working_directory},{file_path}) failed. Exception {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Prints the contents (up to {MAX_CHARS} characters) of a specific file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema
            (
                type=types.Type.STRING,
                description="File path relative to working directory",
            ),
        },
    ),
)

def test():
    print(get_file_content("calculator", "main.py"))

if __name__ == "__main__":
    test()