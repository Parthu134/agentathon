import subprocess
import requests

FILE_TO_RUN = "main.py"   
WEBHOOK_URL = "https://workflow.ccbp.in/webhook-test/error-log"

try:
    result = subprocess.run(
        ["python", FILE_TO_RUN],
        capture_output=True,
        text=True,
        check=True
    )

    print("✅ Code ran successfully")

except subprocess.CalledProcessError as e:
    error_output = e.stderr

    print("❌ Error detected:\n", error_output)

    # Read full code
    with open(FILE_TO_RUN, "r") as f:
        code = f.read()

    # Send to n8n
    requests.post(WEBHOOK_URL, json={
        "error": error_output,
        "code": code
    })