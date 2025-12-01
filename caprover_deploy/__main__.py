import argparse
import json

import requests

parser = argparse.ArgumentParser(
    description="CapRover deployment helper: updates an app's image via the HTTP API"
)
parser.add_argument("--caprover-url", required=True, help="Caprover server url")
parser.add_argument("--app-name", required=True, help="Caprover app name")
parser.add_argument("--app-token", required=True, help="Caprover app cli token")
parser.add_argument("--image-name", required=True, help="The docker image name")


def main():
    args = parser.parse_args()
    caprover_url = args.caprover_url.rstrip("/")
    response = requests.post(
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
    print(response.text)
    response.raise_for_status()


if __name__ == "__main__":
    main()
