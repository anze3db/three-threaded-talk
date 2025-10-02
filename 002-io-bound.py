from time import perf_counter

import httpx

spots = {
    "carcavelos": "https://services.surfline.com/kbyg/spots/forecasts?spotId=5842041f4e65fad6a7708bc0",
    "ericeira": "https://services.surfline.com/kbyg/spots/forecasts?spotId=5842041f4e65fad6a7708bc2",
    "guincho": "https://services.surfline.com/kbyg/spots/forecasts?spotId=5842041f4e65fad6a7708e64",
    "costa da caparica": "https://services.surfline.com/kbyg/spots/forecasts?spotId=5842041f4e65fad6a7708e65",
    "peniche": "https://services.surfline.com/kbyg/spots/forecasts?spotId=58bdf3a70cec4200133464f2",
}


def main():
    for spot, url in spots.items():
        response = httpx.get(url)
        surf = response.json()["data"]["forecasts"][0]["surf"]

        print(f"{surf['min']:.2f} - {surf['max']:.2f}m @ {spot}")


if __name__ == "__main__":
    start_time = perf_counter()
    main()
    end_time = perf_counter()
    execution_time = end_time - start_time
    print(f"\nExecution time: {execution_time:.2f} seconds")
