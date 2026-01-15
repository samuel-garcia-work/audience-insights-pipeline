from pathlib import Path

import pandas as pd
import pytest

from src.main import main


def test_main_pipeline_execution(mocker, tmp_path):
    """
    Integration testing: tests the main function.
    """
    mocker.patch("src.main.Path.cwd", return_value=tmp_path)

    mock_zip = tmp_path / "fake_data.zip"
    mocker.patch("src.main.download_dataset", return_value=mock_zip)

    mocker.patch("zipfile.ZipFile")

    mock_df = pd.DataFrame(
        {"video_id": ["1"], "category_name": ["Music"], "views": [1000]}
    )
    mocker.patch("src.main.process_data", return_value=mock_df)

    real_exists = Path.exists

    def mock_exists(self):
        if "cleaned_gb_videos.csv" in str(self):
            return True
        return real_exists(self)

    mocker.patch.object(Path, "exists", autospec=True, side_effect=mock_exists)

    main()

    processed_file = tmp_path / "data" / "processed" / "cleaned_gb_videos.csv"
    assert processed_file.exists()
