import requests
import time
from config import PROMETHEUS_URL, TOKEN, VERIFY_SSL

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

def query_range(query, hours=5, step="5m"):
    end = int(time.time())
    start = end - (hours * 3600)

    url = f"{PROMETHEUS_URL}/api/v1/query_range"

    params = {
        "query": query,
        "start": start,
        "end": end,
        "step": step
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        verify=VERIFY_SSL
    )

    response.raise_for_status()

    return response.json()