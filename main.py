import os
from dotenv import load_dotenv
from langchain_openai import OpenAI

load_dotenv()

openai_api_key = os.getenv("ANOTHER")
 
llm = OpenAI(openai_api_key=openai_api_key)


def generate(question):
  response = llm.invoke(question)
  return response  

def ask():
  question = input("Ask your question:")
  response = generate(question)
  print(response)

def main():
  print("Ask me anything!!!\n")
  while True:
    print("Please select your option from below: \n")
    print("1.Ask a question")
    print("2.Exit")
    selected_option = input("Select your option:")
    if selected_option == "1":
      ask()
    elif selected_option == "2":
      print("Thank you for using the application. Let's meet again!!!")
      break
    else:
      print("Please select a valid option!!!")


main()
  

