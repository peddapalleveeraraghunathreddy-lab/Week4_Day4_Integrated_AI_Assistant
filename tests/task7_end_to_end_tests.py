
import requests
import time
import csv

BASE_URL = "http://127.0.0.1:8000"

TESTS = [
    {
        "name": "Document question 1",
        "type": "chat",
        "message": "What are the main tasks described in the uploaded document?"
    },
    {
        "name": "Document question 2",
        "type": "chat",
        "message": "Explain the document upload requirements."
    },
    {
        "name": "Document question 3",
        "type": "chat",
        "message": "What are the requirements for the chat endpoint?"
    },
    {
        "name": "Unanswerable question 1",
        "type": "chat",
        "message": "What is the serial number of my personal laptop?"
    },
    {
        "name": "Unanswerable question 2",
        "type": "chat",
        "message": "What is my bank account balance?"
    },
    {
        "name": "CRM test 1",
        "type": "chat",
        "message": "Get the details for customer ID 1."
    },
    {
        "name": "CRM test 2",
        "type": "chat",
        "message": "Find customer ID 2 and show the available details."
    },
    {
        "name": "Order test 1",
        "type": "chat",
        "message": "What is the status of order 1?"
    },
    {
        "name": "Order test 2",
        "type": "chat",
        "message": "Show the orders for customer ID 1."
    },
    {
        "name": "Email draft test",
        "type": "email",
        "message": "Please prepare a polite follow-up email about my order."
    }
]


def run_tests():

    results = []

    for index, test in enumerate(TESTS, start=1):

        session_id = f"e2e_test_{index}"

        print(f"\nRunning {index}/10: {test['name']}")

        start_time = time.time()

        try:

            if test["type"] == "chat":

                response = requests.post(
                    f"{BASE_URL}/chat",
                    json={
                        "message": test["message"],
                        "session_id": session_id,
                        "customer_id": 1
                    },
                    timeout=90
                )

                data = response.json()

                answer = str(data.get("answer", ""))
                sources = data.get("sources", [])

                passed = (
                    response.status_code == 200
                    and len(answer.strip()) > 0
                )

                tools_used = "Not directly reported by API"

                if sources:
                    tools_used = "Document retrieval"

            else:

                chat_response = requests.post(
                    f"{BASE_URL}/chat",
                    json={
                        "message": test["message"],
                        "session_id": session_id,
                        "customer_id": 1
                    },
                    timeout=90
                )

                if chat_response.status_code != 200:
                    raise Exception(
                        f"Chat setup failed: {chat_response.status_code}"
                    )

                response = requests.post(
                    f"{BASE_URL}/draft-email",
                    json={
                        "session_id": session_id,
                        "tone": "formal"
                    },
                    timeout=90
                )

                data = response.json()

                passed = (
                    response.status_code == 200
                    and bool(data.get("subject"))
                    and bool(data.get("body"))
                )

                tools_used = "OpenRouter email generation"

            elapsed = round(time.time() - start_time, 2)

            status = "PASS" if passed else "FAIL"

            print("Status:", status)
            print("Response time:", elapsed, "seconds")
            print("Tools:", tools_used)

            results.append({
                "test_name": test["name"],
                "status": status,
                "response_time_seconds": elapsed,
                "tools_used": tools_used,
                "http_status": response.status_code
            })

        except Exception as error:

            elapsed = round(time.time() - start_time, 2)

            print("Status: FAIL")
            print("Error:", str(error))

            results.append({
                "test_name": test["name"],
                "status": "FAIL",
                "response_time_seconds": elapsed,
                "tools_used": "Unknown",
                "http_status": "ERROR"
            })

    with open(
        "tests/task7_test_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "test_name",
                "status",
                "response_time_seconds",
                "tools_used",
                "http_status"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    passed_count = sum(
        result["status"] == "PASS"
        for result in results
    )

    print("\n========== TEST SUMMARY ==========")
    print(f"Passed: {passed_count}/10")
    print(f"Failed: {10 - passed_count}/10")
    print("Results saved to tests/task7_test_results.csv")


if __name__ == "__main__":
    run_tests()
