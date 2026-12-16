
import os
import csv
import json
import requests

from dotenv import load_dotenv


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(BASE_DIR, "data")


ENV_FILE = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_FILE)

API_KEY = os.getenv("API_KEY")

if API_KEY:
    print("API_KEY loaded successfully")
else:
    print("API_KEY not found - continuing without API key")

employees=[]

EMPLOYEE_FILE = os.path.join(
    BASE_DIR, "data", "employees.csv"
)

print("Project folder:", BASE_DIR)
print("CSV exists:", os.path.exists(EMPLOYEE_FILE))

if not os.path.exists(EMPLOYEE_FILE):
    raise FileNotFoundError(EMPLOYEE_FILE)
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])

        employees.append(row)


print("\nRows read:", len(employees))



with open("employees.json", "w", encoding="utf-8") as file:

    json.dump(employees, file, indent=4)

print("employees.json created successfully")


high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]

print("High earners:", len(high_earners))


with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(high_earners)

print("high_earners.csv created successfully")


API_URL = "https://jsonplaceholder.typicode.com/users"

print("\nFirst 3 API users:")

try:

    response = requests.get(API_URL, timeout=5)

    response.raise_for_status()

    users = response.json()

    # first 3 users
    for user in users[:3]:

        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )


# timeout error
except Timeout:
    print("Error: API request timed out")


# connection error
except ConnectionError:
    print("Error: Unable to connect to API")

except HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:
    print("Request Error:", e)


try:

    url_404 = "https://jsonplaceholder.typicode.com/users/9999"

    response = requests.get(url_404, timeout=5)

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

    else:
        response.raise_for_status()
        print("Unexpected response:", response.status_code)


except Timeout:
    print("404 request timed out")

except ConnectionError:
    print("404 request connection failed")

except HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:
    print("Request Error:", e)


try:

    parsed_users = []

    for user in users:

        address = user.get("address", {})
        company = user.get("company", {})

        user_data = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),

            # Nested JSON fields
            "city": address.get("city"),
            "street": address.get("street"),
            "company_name": company.get("name")
        }

        parsed_users.append(user_data)


# Save parsed data to users.json

    with open("users.json", "w", encoding="utf-8") as file:

        json.dump(parsed_users, file, indent=4)

    print("\nusers.json created successfully")


except NameError:
    print("Users data unavailable because API request failed")


print("\nTask 2 completed!")
