import pytest
import requests

from src.downloader import download_dataset


def test_download_dataset_success(mocker):
    """
    Test extraction function.
    """
    mocker.patch(
        "src.downloader.get_kaggle_auth",
        return_value={"username": "test", "key": "123"},
    )
    mock_get = mocker.patch("requests.get")
    mock_get.return_value.status_code = 200
    mock_get.return_value.content = b"fake zip content"

    mocker.patch("pathlib.Path.exists", return_value=False)
    mocker.patch("builtins.open", mocker.mock_open())

    result = download_dataset()

    assert "youtube-new.zip" in str(result)
    mock_get.assert_called_once()
