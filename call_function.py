from google.genai import types

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(function_call_part, verbose, working_directory="./calculator"):
    function_name = function_call_part.name
    function_args = function_call_part.args

    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f"Calling function: {function_name}")

    if function_name not in function_map:
        error_msg = f"Error: Unknown function '{function_name}'"
        if verbose:
            print(f"-> {error_msg}")
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": error_msg},
                )
            ],
        )

    function_to_call = function_map[function_name]

    # Add working_directory to the arguments
    function_args["working_directory"] = working_directory

    try:
        # Call the function with the arguments
        result = function_to_call(**function_args)

        function_call_result = types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": result},
                )
            ],
        )

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

        return function_call_result

    except Exception as e:
        error_msg = f"Error executing function '{function_name}': {str(e)}"
        if verbose:
            print(f"-> {error_msg}")
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": error_msg},
                )
            ],
        )
