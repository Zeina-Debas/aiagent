from google.genai import types
from collections.abc import Callable
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file



from functions.get_files_info import (
    get_files_info,
    schema_get_files_info,
)

from functions.get_file_content import (
    get_file_content,
    schema_get_file_content,
)

from functions.write_file import (
    write_file,
    schema_write_file,
)

from functions.run_python_file import (
    run_python_file,
    schema_run_python_file,
)
function_map: dict[str, Callable[..., str]] = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}
def call_function(
    function_call: types.FunctionCall,
    verbose: bool = False,
) -> types.Content:
    function_name = function_call.name or ""

    print(
    f"Calling function: "
    f"{function_call.name}"
    f"({function_call.args})"
    )
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={
                        "error":
                        f"Unknown function: "
                        f"{function_name}"
                    },
                )
            ],
        )
    args = (
        dict(function_call.args)
        if function_call.args
        else {}
    )

    args["working_directory"] = "./calculator"
    function_result = (
        function_map[function_name]
        (**args)
    )
    if verbose:
        print(f"-> {function_result}")
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={
                    "result":
                    function_result
                },
            )
        ],
    )
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ],
)
