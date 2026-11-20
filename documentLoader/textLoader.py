from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

parser = StrOutputParser()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    )

prompt = PromptTemplate(
    template="Summarize the following content:\n\n{content}",
    input_variables=["content"]
)
chain = prompt | model | parser

loader = TextLoader("text.txt", encoding="utf8")

documents = loader.load()

summary = chain.invoke({"content": documents[0].page_content})

#print(documents)
print(type(documents))
print(len(documents))
print(documents[0].page_content)
print(documents[0].metadata)
print(summary)