# Smart Outlier Explainer

Finding an outlier is easy. Explaining it is hard — this tool does both.

## What it does

- Uses standard Pandas/SciPy methods (e.g. standard deviation > 3) to flag numeric outliers in a dataset
- Passes the *entire row context* to an LLM to generate a human-readable hypothesis for *why* the outlier occurred (e.g. "Sales spiked 400% on Nov 24, likely due to Black Friday")
- Appends `Is_Outlier` (Boolean) and `Outlier_Explanation` (String) columns to the dataframe

## Features

- **Z-score detection:** Robust statistics find the numeric anomalies
- **Contextual hypothesis:** The AI reads the surrounding columns (Date, Category, Location) to formulate a reason for the spike or drop
- **Flagging columns:** `Is_Outlier` and `Outlier_Explanation` are added to the data

## Tech Stack

- Python 3.9+ with Pandas
- `click` for the command-line interface
- `python-dotenv`, `openai`, `pandas`, `scipy`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the explainer on your dataset — outliers are flagged and explained in place

## Project Structure

- `src/stat_detector.py` — statistical outlier detection
- `src/ai_explainer.py` — LLM explanation of each outlier

## License

MIT — see the LICENSE file.
