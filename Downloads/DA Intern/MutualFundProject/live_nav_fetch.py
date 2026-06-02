import requests
import json

scheme_codes = [
    119551,
    120503,
    118632,
    119092,
    120841
]

for code in scheme_codes:
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    with open(f"data/raw/{code}.json", "w") as f:
        json.dump(response.json(), f, indent=4)

print("All NAV files downloaded")