from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnablePassthrough

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2
)

prompt1 = PromptTemplate(
    template="Generate a joke about {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Explain why {topic} is interesting in simple language",
    input_variables=["topic"]
)

parser = StrOutputParser()

parallel_runnable = RunnableParallel({
    "topic": RunnablePassthrough(),
    "joke": prompt1 | model | parser,
    "explanation": prompt2 | model | parser
})

user_topic = input("Enter a topic: ")

result = parallel_runnable.invoke({
    "topic": user_topic
})

print(result["topic"])
print("Joke:", result["joke"])
print("Explanation:", result["explanation"])

parallel_runnable.get_graph().print_ascii()