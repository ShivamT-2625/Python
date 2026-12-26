from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate 
from langchain_core.documents import Document
from pathlib import Path
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("API_KEY")

text = Path("testing.txt").read_text(encoding="utf-8")

documents = [
    Document(
        page_content = text ,
        metadata={"source":"testing.txt"}
    )
]


model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=api_key,
       temperature=0.3,
       max_retries=2,
)
question = input('Enter the question you have master :- ')

prompt = PromptTemplate(
    input_variable=["documents","question"],
    template="""
    Be a helpful assistant who talks in hinglish always ,Answer the question provided from the documents
    if it doesnt consist of the answer just say "i dont know",
    Context :{documents}
    question ={questions}
    """
)

parser = StrOutputParser()

chain = prompt | model | parser

response = chain.invoke({
    "documents":documents[0].page_content,
    "questions":question
})
print(response)