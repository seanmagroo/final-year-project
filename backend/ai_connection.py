from openai import OpenAI
from ai_tools import tools, executeTool

def askAI(question):

    client = OpenAI()

    response = client.responses.create(
        model= "gpt-6-luna",
        input= question,
        tools= tools
    )

    for item in response.output:
        if item.type == "function_call":
            toolResult = executeTool(item.name)
            print(toolResult)
    
    return response.output_text

if __name__ == "__main__":

    question = input("Ask AI assistant a question: ")
    print(askAI(question))