from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2)

prompt = PromptTemplate(
    template = "Generate a joke about {topic}",
    input_variables=['topic']
)

parser = StrOutputParser()

runnable = RunnableSequence(prompt,model,parser)

user_topic = input("Enter a topic for the joke: ")
result = runnable.invoke({'topic': user_topic})
print(result)

runnable.get_graph().print_ascii()

