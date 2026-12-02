from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

parser = StrOutputParser()
model = ChatGroq(
    model="openai/gpt-oss-20b",
)

loader  = PyPDFLoader("Shivam_camp.pdf")

docs = loader.load()


prompt = PromptTemplate(
    template="Summarize the following content in five lines:\n\n{content}",
    input_variables=["content"]
)

chain = prompt | model | parser

summary = chain.invoke({"content": docs[0].page_content})

print(summary)