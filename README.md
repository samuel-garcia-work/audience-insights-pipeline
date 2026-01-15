# audience-insights-pipeline


## About The Project

This is a simple Python tool that fetches the latest data from Kaggle via the official API. It parses CSV/JSON into Pandas Dataframes and plots this data into two graphs showing representative insights of Trending Youtube Videos in Great Britain.

### Technologies Used

**Runtime:**
- Python 3.11
- Pandas
- Requests
- python-dotenv

**Testing:**
- pytest
- mypy
- pytest-cov
- factory-boy
- isort
- black
- pre-commit

**Visualization**
- Matplotlib
- Seaborn

### Pre-requisites

**Follow [this link](https://www.python.org/downloads/) to install python3.**

### Setup

Use a virtual environment with:
```
python -m venv venv
```
Activate virtual environment:
```
source venv/bin/activate
```
Install requirements:
```
pip install -r requirements.txt
```

### Kaggle API credentials

Before accessing the API, you need to authenticate using an API token. Follow [Kaggle Account settings](https://www.kaggle.com/settings). Create and account and do this:

    Go to the 'Account' tab on your Kaggle profile.
    Click 'Create New Token'. This will download a file named kaggle.json containing your API credentials.
    Move this file to the appropriate location:
        Linux/OSX: ~/.kaggle/kaggle.json
        Windows: C:\Users&lt;Windows-username&gt;\.kaggle\kaggle.json

**Configuration:** Make sure the permissions are set correctly to keep the file secure.

Check connection has been succesful running this on your terminal:
```
kaggle datasets list
```
A list of the available datasets should appear.

### pre-commit configuration

To ensure your code meets the requirements follow [this link](https://pre-commit.com/) to create a **.pre-commit-config.yaml** file at the root directory. Add all Dev / tooling dependencies to this configuration.

To fix your code run:
```
pre-commit run --all-files
```
Run command one more time to see **Passed** for everything.

### Testing Coverage

Run the test suite with coverage:
```
pytest --cov=src --cov-report=term-missing
```


### Running the Project

Execute the main pipeline at root directory with:
```
python src/main.py
```
### Visualizations

Find "Top Trending Categories" and "Average View Count per Category" graphs in **output/graphs** directory.
