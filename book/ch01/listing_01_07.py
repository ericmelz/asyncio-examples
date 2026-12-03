import time
import requests

def fetch() -> None:
    resp = requests.get("https://www.example.com")
    status = resp.status_code
    print(f"{status=}")


start = time.time()
fetch()
fetch()
end = time.time()
print(f"Elapsed: {end - start:.4f}")
