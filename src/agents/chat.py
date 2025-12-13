from src.agents.agent import graph
from langfuse.langchain import CallbackHandler
from langfuse import get_client

if __name__ == '__main__':
    # Verify connection
    langfuse = get_client()
    if langfuse.auth_check():
        print("Langfuse client is authenticated and ready!")
    else:
        print("Authentication failed. Please check your credentials and host.")

    # Initialize Langfuse CallbackHandler for Langchain (tracing)
    langfuse_handler = CallbackHandler()
    state = {
        "messages": [
            {"role": "system", "content": "You are a precise assistant."},
            {"role": "user", "content": "What time is it?"}
        ],
        "route": None
    }
    while True:
        state = graph.invoke(state, config={"callbacks": [langfuse_handler]})
        print(f'\nAgent: {state["messages"][-1].content}\n')
        query = input("User: ")

        if query and query.lower() == "quit":
            break
        if query:
            state["messages"].append({"role": "user", "content": query})
