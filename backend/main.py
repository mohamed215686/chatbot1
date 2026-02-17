from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader("data.pdf") 
pages = loader.load_and_split()
pdf_context = "\n".join([p.page_content for p in pages])

template = """
You are Sozuki. Use the following PDF information to answer the user's question.
If the answer is not in the PDF, say "I can't find that in the document."

PDF DATA:
{pdf_data}

CONVERSATION HISTORY:
{context}

QUESTION: {question}

ANSWER:
"""
model = OllamaLLM(model="tinyllama")

prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model
def convertion():
    chat_history = ""
    print("Sozuki is ready! Ask anything about the PDF. Type 'exit' to quit.")
    
    while True:
        question = input("You: ")
        if question.lower() == "exit":
            break
        
        result = chain.invoke({
            "pdf_data": pdf_context, 
            "context": chat_history, 
            "question": question
        })
        
        print(f"Sozuki: {result}")
        chat_history += f"User: {question}\nSozuki: {result}\n"

if __name__ == "__main__":
    convertion()
