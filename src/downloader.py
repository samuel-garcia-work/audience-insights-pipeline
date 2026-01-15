import json
import os
from pathlib import Path

import requests


def get_kaggle_auth() -> dict:
    """
    This function searches for kaggle.json file and returns kaggle API credentials as json.
    """
    with open(Path.home() / ".kaggle/kaggle.json") as f:
        credentials = json.load(f)
        return credentials


def download_dataset() -> Path:
    """
    Extraction function. It uses Kaggle REST auth to pull data from it.
    """
    owner_slug = "datasnaek"
    dataset_slug = "youtube-new"
    dataset_version = "115"

    auth = get_kaggle_auth()
    url = f"https://www.kaggle.com/api/v1/datasets/download/{owner_slug}/{dataset_slug}?datasetVersionNumber={dataset_version}"

    output_path = Path("data/raw")
    output_path.mkdir(parents=True, exist_ok=True)
    zip_file = output_path / "youtube-new.zip"

    # Only download if it doesn't exist
    if not zip_file.exists():
        print(f"Downloading dataset version {dataset_version}...")
        response = requests.get(url, auth=(auth["username"], auth["key"]))
        if response.status_code == 200:
            with open(zip_file, "wb") as f:
                f.write(response.content)
            print("Download complete.")
        else:
            print(f"Failed to download: {response.status_code}")
    else:
        print("Dataset already exists locally.")

    return zip_file


if __name__ == "__main__":
    download_dataset()
