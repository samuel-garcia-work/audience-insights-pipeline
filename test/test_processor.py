import json

import pandas as pd
import pytest

from src.processor import process_data


def test_process_data_mapping(tmp_path):
    """
    Tests transformation function.
    """
    csv_file = tmp_path / "test_videos.csv"
    csv_content = pd.DataFrame(
        {
            "video_id": ["abc", "123"],
            "category_id": [1, 10],
            "title": ["Funny Cat", "Music Video"],
        }
    )
    csv_content.to_csv(csv_file, index=False)

    json_file = tmp_path / "test_categories.json"
    category_data = {
        "items": [
            {"id": "1", "snippet": {"title": "Film & Animation"}},
            {"id": "10", "snippet": {"title": "Music"}},
        ]
    }
    with open(json_file, "w") as f:
        json.dump(category_data, f)

    df = process_data(csv_file, json_file)

    assert "category_name" in df.columns
    assert df.loc[df["category_id"] == 1, "category_name"].iloc[0] == "Film & Animation"
    assert df.loc[df["category_id"] == 10, "category_name"].iloc[0] == "Music"
    assert len(df) == 2
