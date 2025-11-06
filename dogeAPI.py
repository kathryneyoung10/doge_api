import requests
import pandas as pd

base_url = "https://api.doge.gov/savings/grants?sort_by=date&sort_order=desc&page={}&per_page=100"

def get_one_page(page_number):
    url = base_url.format(page_number)
    print("Requesting page:", page_number)
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        grants = data["result"]["grants"]
        print("Grants found on this page:", len(grants))
        return grants
    else:
        print("Error:", response.status_code)
        return []

print("Getting all Doge grant data...")

all_grants = []
page = 1

while True:
    grants = get_one_page(page)
    if not grants:   # if list is empty, stop looping
        break
    all_grants.extend(grants)
    page += 1

print("\nTotal grants collected:", len(all_grants))

df = pd.DataFrame(all_grants)
print(df.head())

if not df.empty and "date" in df.columns and "savings" in df.columns:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["year_month"] = df["date"].dt.to_period("M")
    summary = df.groupby("year_month")["savings"].sum().reset_index()
    print("\nSummary by month:")
    print(summary)
else:
    print("No valid data or missing columns.")
