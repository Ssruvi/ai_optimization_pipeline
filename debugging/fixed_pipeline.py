import random
import time
import json


def planner(query):
    print("Planner Agent Started...")
    time.sleep(1)
    return f"Plan created for: {query}"


def retriever(plan):
    print("Retriever Agent Started...")

    for attempt in range(3):
        try:
            time.sleep(1)

            if random.choice([True, False, False]):
                raise TimeoutError

            return {
                "docs": [
                    "Python decorators modify the behavior of functions.",
                    "They are commonly used for logging, caching and authentication."
                ]
            }

        except TimeoutError:
            print(f"Retry {attempt+1}/3...")

    raise TimeoutError("Retriever failed after 3 retries.")


def writer(data):

    print("Writer Agent Started...")
    time.sleep(1)

    answer = {
        "answer": "Python decorators modify the behavior of functions."
    }

    return json.dumps(answer)


def validate_json(output):

    try:
        return json.loads(output)

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON received.")


def pipeline(query):

    print("\nStarting Improved Pipeline...\n")

    try:

        plan = planner(query)

        docs = retriever(plan)

        output = writer(docs)

        validated = validate_json(output)

        print("\nValidated Output:")
        print(validated)

    except Exception as e:
        print("Pipeline Failed:", e)


pipeline("Explain Python decorators")