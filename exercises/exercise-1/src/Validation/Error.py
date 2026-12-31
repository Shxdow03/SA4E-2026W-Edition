import sys
import inspect
import json


def error(error_class: str, message: str, error_file: str, **parameters):
    try:
        match error_class:
            case "FileNotFoundError":
                print("Provided file doesn't exist.")
            case "JSONDecodeError":
                print("Provided JSON content is not valid.")
            case "KeyError":
                print(f"Provided configuration file doesn't provide the necessary {parameters['entity']} sections ({message}).")
            case "ModuleNotFoundError":
                print(f"Provided {parameters['entity']} component doesn't exist: {parameters['component']}")
            case "TypeError":
                print(f"Provided configuration file doesn't provide the necessary {parameters['entity']} parameters.")
                print(f"Required signature: {inspect.signature(parameters["signature"])}")
            case "ValidationError":
                print("Incoming/Outgoing message doesn't contain valid json.")
            case "ValueError":
                print(f"Given values for message attribute '{parameters["attribute"]}' are not valid.")
            case "Again":
                print(f"Timeout value of {parameters['timeout']}s was reached.")
                print("=" * 20)
                print(json.dumps(parameters['content'], indent=2, ensure_ascii=False))
                print("=" * 20)
            case "ResponseError":
                print("Failure to access Ollama with provided API key.")
            case "TooManyRequestsResponseError":
                print("Upstream provider of OpenRouter reported that model is not reachable.")
            case "LocalProtocolError":
                print("Provided API key is an empty/illegal value.")
            case "UnauthorizedResponseError":
                print("Failure to access OpenRouter with provided API key.")
            case "TimeoutError":
                print("Aborting to avoid infinite loop.")
            case _:
                print(f"Not identified error type {error_class} has occured.")

    finally:
        print(f"Error: {message}")
        print(f"Trace: Error occured in file {error_file}.")
        print("\n")
        sys.exit(1)