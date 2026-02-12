import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        #Check file path valid
        valid_target = os.path.commonpath([working_dir_abs, target]) == working_dir_abs

        #check valid file
        if not valid_target:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        #Make sure all parent directories for file_path exist
        os.makedirs(os.path.dirname(target), exist_ok=True)

        #Open file and overwrite its contents with content parameter
        with open(target, "w") as f:
            f.write(content)

        #tell the user that the write was successful        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'    
    except Exception as e:
        return f"Error: write_file({working_directory},{file_path},{content}) failed. Exception {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema
            (
                type=types.Type.STRING,
                description="File path relative to working directory",
            ),
            "content": types.Schema
            (
                type=types.Type.STRING,
                description="Content to be written to thhe file",
            ),
        },
    ),
)

def test():
    print(write_file("../calculator", "pkg/morelorem.txt", "wait, this isn't lorem ipsum"))

if __name__ == "__main__":
    test()