from langchain_ollama import OllamaLLM

llm = OllamaLLM(
    model="llama3"
)
user_input = input("Enter the topic you want to learn:- ")
response = llm.invoke(user_input)

print("Here is a brief explanation of", user_input, "in 5 lines:")
print("----------------------------------------------------------------------------")
print(response)
