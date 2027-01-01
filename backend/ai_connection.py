from openai import OpenAI
from ai_tools import tools, executeTool
import json

def askAI(question):

    client = OpenAI()

    response = client.responses.create(
        model= "gpt-6-luna",
        input= question,
        tools= tools
    )

    toolOutputs = []

    for item in response.output:
        if item.type == "function_call":
            toolResult = executeTool(item.name)

            toolOutputs.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(toolResult)
            })

    if toolOutputs:
        response = client.responses.create(
            model= "gpt-6-luna",
            previous_response_id=response.id,
            input=toolOutputs,
            tools=tools,
            tool_choice="none"
        )

    return response.output_text

if __name__ == "__main__":

    while True:
        question = input("Ask AI assistant a question: ")
        print(askAI(question))