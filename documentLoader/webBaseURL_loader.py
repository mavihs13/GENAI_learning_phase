#import os
from langchain_community.document_loaders import WebBaseLoader

#os.environ["USER_AGENT"] = "LangChainLearning/1.0"

#url = "https://hiringcafe.com/classic?searchState=%7B%22dateFetchedPastNDays%22%3A2%2C%22roleYoeRange%22%3A%5B0%2C1%5D%7D&page=1"

url = 'https://github.com/mavihs13/GENAI_learning_phase'

loader = WebBaseLoader(url)

data = loader.load()

print("Total documents:", len(data))

for doc in data:
    print("Metadata:", doc.metadata)
    print("Content:", doc.page_content[:2000])