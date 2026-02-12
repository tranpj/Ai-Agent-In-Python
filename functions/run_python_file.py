import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        #Check file path valid
        valid_target = os.path.commonpath([working_dir_abs, absolute_file_path]) == working_dir_abs

        #check valid directory
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not absolute_file_path.endswith('py'):
            return f'Error: "{file_path}" is not a Python file'
        
        #run command with arguments
        command = ["python", absolute_file_path]
        if args != None:
            command.extend(args)

        ret = []

        process = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        returncode = process.returncode
        out = process.stdout
        err = process.stderr
        
        if returncode != 0:
            ret.append(f"Process exited with code {returncode}")
        
        if not out and not err:
            ret.append("No output produced")
        else:
            if out:
                ret.append(f"STDOUT: {out}")
            if err:
                ret.append(f"STDERR: {err}")         

        return "\n".join(ret)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with the passed arguements",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema
            (
                type=types.Type.STRING,
                description="File path relative to working directory",
            ),
            "args": types.Schema
            (
                type=types.Type.ARRAY,
                description="Optional list of string arguments passed to the python program",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional string arguments passed to the python program",
                ),
            ),
        },
    ),
)

def test():
    print(run_python_file("calculator", "main.py"))

if __name__ == "__main__":
    test()