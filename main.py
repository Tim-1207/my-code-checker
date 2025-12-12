import os
from dotenv import load_dotenv
from google import genai
import argparse
from prompts import system_prompt
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise Exception("Kein API-Key gefunden!")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file],
)

client = genai.Client(api_key=api_key)


def main():
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    
    for step in range(20):
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]))

        if response.usage_metadata is None:
            raise RuntimeError("Kein Zugriff auf usage_metadata möglich. API Anfrage gescheitert.")


        if args.verbose:
            print(f'\n=== Agent-Schritt {step + 1} ===')
            print(f'User prompt: {args.prompt}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
    
    
        candidates = response.candidates              # [PDF] Kandidaten-Antworten des Modells holen
        if not candidates:                            # [PDF] Wenn gar keine Antwort da ist → Fehler
            raise RuntimeError("Keine candidates im Response erhalten")

        for candidate in candidates:                  # [PDF] Jede Kandidaten-Antwort durchgehen
            messages.append(candidate.content)        # [PDF] Inhalt als neue Message ans Gespräch anhängen
    
    
    
        calls = response.function_calls 

        function_response = []

        if calls:  
            for call in calls:
                function_call_result = call_function(call, verbose=args.verbose)

                if not function_call_result.parts[0].function_response.response: 
                    raise Exception("Fatal: function response missing")

                function_response.append(function_call_result.parts[0])
            
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
    
        if function_response:
            tool_results_message = types.Content(role="user", parts=function_response)
            messages.append(tool_results_message) 
    
        else:
            print(f'Response:\n{response.text}')
            break

  
    else:
        if args.verbose:
            print("Maximale Anzahl Agenten-Schritte erreicht, ohne finale Antwort.")

if __name__ == "__main__":
    main()
