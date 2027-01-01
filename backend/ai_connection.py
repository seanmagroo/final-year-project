from openai import OpenAI

def askAI(question):

    client = OpenAI()

    response = client.responses.create(
        model= "gpt-6-luna",
        input= question
    )

    return response.output_text

if __name__ == "__main__":

    question = input("Ask AI assistant a question: ")
    print(askAI(question))