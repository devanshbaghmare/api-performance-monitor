
import requests
import time


def check_api(url):
    try:
        start_time = time.perf_counter()

        response = requests.get(url, timeout=10)

        end_time = time.perf_counter()

        response_time = (end_time - start_time) * 1000

        return {
            "url": url,
            "status_code": response.status_code,
            "response_time": round(response_time, 2),
            "status": "Success" if response.ok else "Failed",
            "error": None
        }

    except requests.RequestException as error:
        return {
            "url": url,
            "status_code": "Error",
            "response_time": None,
            "status": "Failed",
            "error": str(error)
        }
