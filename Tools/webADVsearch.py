from langchain_community.tools import DuckDuckGoSearchResults
from Tools.helperFun import get_actual_url

# Step 1: Configure search
search = DuckDuckGoSearchResults(
    max_results=5,
    output_format="list",
    keys_to_include=["title", "link", "snippet"]
)

# Step 2: Search continuously
while True:

    query = input("\nWhat do you want to search? ")

    # Exit condition
    if query.lower().strip() == "exit":
        print("Exiting search assistant...")
        break

    # Input validation
    if not query.strip():
        print("Please enter a valid search query.")
        continue

    try:
        # Step 3: Execute search
        results = search.invoke(query)

        # Step 4: Display individual results
        if not results:
            print("No results found.")
            continue

        print(f"\nFound {len(results)} results:\n")

        for index, result in enumerate(results, start=1):

            print(f"Result {index}")
            print("Title:", result.get("title", "N/A"))
            # print("URL:", result.get("link", "N/A"))
            actual_url = get_actual_url(result["link"])
            print("URL:", actual_url)
            print("Description:", result.get("snippet", "N/A"))
            print("-" * 60)

    except Exception as e:
        print("Search failed:", e)