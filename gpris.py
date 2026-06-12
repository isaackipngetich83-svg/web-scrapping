import requests

headers = {"User-Agent": "Mozilla/5.0"}
page = requests.get("https://gpris.go.ke/api/projects", headers=headers)
data = page.json()

projects = data["data"]

for project in projects:
    print("Name:", project["name"])
    print("Sector:", project["sector"])
    print("Status:", project["progress"]["status"])
    print("---")
