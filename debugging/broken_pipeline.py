import random
import time
import json


def planner(query):
    print("Planner Agent Started...")
    time.sleep(1)
    return f"Plan created for: {query}"


def retriever(plan):
    print("Retriever Agent Started...")
    time.sleep(1)

    # Simulate timeout
    if random.choice([True, False, False]):
        raise TimeoutError("Retriever timed out while fetching documents.")

    return {
        "docs": [
            "Python decorators modify functions.",
            "Decorators are useful for logging and authentication."
        ]
    }


def writer(data):
    print("Writer Agent Started...")
    time.sleep(1)

    # Simulate malformed JSON
    if random.choice([True, False, False]):
        return '{"answer":"Decorators are useful"'  # Missing closing brace

    # Simulate incorrect answer
    if random.choice([True, False]):
        return json.dumps({
            "answer": "Python decorators are used for database indexing."
        })

    return json.dumps({
        "answer": "Python decorators modify the behavior of functions."
    })


def pipeline(query):

    print("\nStarting Pipeline...\n")

    try:

        plan = planner(query)

        docs = retriever(plan)

        output = writer(docs)

        print("\nPipeline Output:")
        print(output)

    except TimeoutError as e:
        print("\nERROR:", e)


pipeline("Explain Python decorators")