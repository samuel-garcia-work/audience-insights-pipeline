import json

import pandas as pd


def process_data(csv_path: Path, json_path: Path) -> pd.DataFrame:
    """
    Transformation layer. This function pases CSV/JSON into Pandas Dataframes.
    """
    df = pd.read_csv(csv_path)

    with open(json_path, "r") as f:
        categories = json.load(f)

    cat_map = {item["id"]: item["snippet"]["title"] for item in categories["items"]}

    df["category_name"] = df["category_id"].astype(str).map(cat_map)

    return df


if __name__ == "__main__":
    process_data()
