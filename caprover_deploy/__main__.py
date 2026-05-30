import argparse
import json
import time
from functools import partial

import requests
from requests.exceptions import HTTPError

parser = argparse.ArgumentParser(
    description="CapRover deployment helper: updates an app's image via the HTTP API"
)
parser.add_argument("--caprover-url", required=True, help="Caprover server url")
parser.add_argument("--app-name", required=True, help="Caprover app name")
parser.add_argument("--app-token", required=True, help="Caprover app cli token")
parser.add_argument("--image-name", required=True, help="The docker image name")

sleep_times = [10, 20, 30, 60, 60, 60, -1]


def main():
    args = parser.parse_args()
    caprover_url = args.caprover_url.rstrip("/")
    request_post = partial(
        requests.post,
        f"{caprover_url}/api/v2/user/apps/appData/{args.app_name}",
        headers={"x-captain-app-token": args.app_token, "x-namespace": "captain"},
        json={
            "captainDefinitionContent": json.dumps(
                {
                    "schemaVersion": 2,
                    "imageName": args.image_name,
                }
            ),
        },
    )
    response = retry_429(request_post)
    print(response.text)
    response.raise_for_status()


def retry_429(f):
    for sleep_time in sleep_times:
        try:
            return f()
        except HTTPError as e:
            if e.status_code == 429 and sleep_time >= 0:
                print(f"Received HTTP Too Many Requests, sleeping for {sleep_time}")
                time.sleep(sleep_time)
                continue
            raise e


if __name__ == "__main__":
    main()
