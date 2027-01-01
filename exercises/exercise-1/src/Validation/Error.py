import sys
import inspect
import json


def error(error_class: str, message: str, error_file: str, **parameters):
    try:
        match error_class:
            case "FileNotFoundError":
                print("Provided file doesn't exist.", flush=True)
            case "JSONDecodeError":
                print("Provided JSON content is not valid.", flush=True)
            case "KeyError":
                print(f"Provided configuration file doesn't provide the necessary {parameters['entity']} sections ({message}).", flush=True)
            case "ModuleNotFoundError":
                print(f"Provided {parameters['entity']} component doesn't exist: {parameters['component']}", flush=True)
            case "TypeError":
                print(f"Provided configuration file doesn't provide the necessary {parameters['entity']} parameters.", flush=True)
                print(f"Required signature: {inspect.signature(parameters["signature"])}", flush=True)
            case "ValidationError":
                print("Incoming/Outgoing message doesn't contain valid json.", flush=True)
            case "ValueError":
                print(f"Given values for message attribute '{parameters["attribute"]}' are not valid.", flush=True)
            case "Again":
                print(f"Timeout value of {parameters['timeout']}s was reached.", flush=True)
                print("=" * 20, flush=True)
                print(json.dumps(parameters['content'], indent=2, ensure_ascii=False), flush=True)
                print("=" * 20, flush=True)
            case "ResponseError":
                print("Ollama responded with an error to the request.", flush=True)
            case "TooManyRequestsResponseError":
                print("Upstream provider of OpenRouter reported that model is not reachable.", flush=True)
            case "LocalProtocolError":
                print("Provided API key is an empty/illegal value.", flush=True)
            case "UnauthorizedResponseError":
                print("Failure to access OpenRouter with provided API key.", flush=True)
            case "TimeoutError":
                print("Aborting to avoid infinite loop.", flush=True)
            case "NameError":
                print("Accessed name is either not defined or not imported.", flush=True)
            case "AttributeError":
                print("Given object type doesn't have the used attribute/function.", flush=True)
            case "ConnectionError":
                print("Couldn't reach Ollama on the provided endpoint.", flush=True)
            case _:
                print(f"Not identified error type {error_class} has occured.", flush=True)

    finally:
        print(f"Error: {message}", flush=True)
        print(f"Trace: Error occured in file {error_file}.", flush=True)
        print("\n", flush=True)
        sys.exit(1)