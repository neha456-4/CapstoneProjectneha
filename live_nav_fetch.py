import requests
import pandas as pd

scheme_codes = [
    "119551",
    "120503",
    "118632",
    "119092",
    "120841"
]

for code in scheme_codes:

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    data = response.json()

    df = pd.DataFrame(data["data"])

    file_name = f"data/raw/nav_{code}.csv"

    df.to_csv(file_name, index=False)

    print(f"{file_name} saved successfully!")