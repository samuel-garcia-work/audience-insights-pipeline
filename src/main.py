import os
import zipfile
from pathlib import Path

from src.downloader import download_dataset
from src.processor import process_data
from src.visualizer import create_visualizations


def main():
    """
    The main function orchestrates the whole pipeline.
    """
    # 1. Define Paths
    project_root = Path(__file__).parent.parent
    raw_dir = project_root / "data" / "raw"
    processed_dir = project_root / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    # 2. Extract
    zip_path = download_dataset()
    csv_name = "GBvideos.csv"
    json_name = "GB_category_id.json"

    print("Extracting files...")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extract(csv_name, path=raw_dir)
        zip_ref.extract(json_name, path=raw_dir)

    # 3. Transform
    print("Transforming data...")
    df = process_data(raw_dir / csv_name, raw_dir / json_name)

    df.to_csv(processed_dir / "cleaned_gb_videos.csv", index=False)
    print(f"Transformation complete. Processed {len(df)} rows.")

    # 4. Graphing
    output_dir = project_root / "output" / "graphs"
    output_dir.mkdir(parents=True, exist_ok=True)

    create_visualizations(df, output_dir)


if __name__ == "__main__":
    main()
