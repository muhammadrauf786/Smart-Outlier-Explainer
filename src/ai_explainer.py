"""
Day 071 - Smart Outlier Explainer
src/ai_explainer.py

Queries OpenAI to generate hypotheses explaining outlier triggers.
CLI entry point.
"""

import os
import sys
import json
import click
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .stat_detector import find_zscore_outliers

load_dotenv()

class OutlierExplainer:
    def __init__(self):
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            print("Warning: OPENAI_API_KEY not configured. Running in mock explainer mode.")
            self.client = None
        else:
            self.client = openai.OpenAI(api_key=key)

    def explain_outlier_row(self, row: dict, num_col: str) -> str:
        """Asks OpenAI to formulate a hypothesis for the value anomaly in num_col using row metadata."""
        if not self.client:
            return f"Mock Outlier Hypothesis: High value detected for column '{num_col}'."
            
        system_prompt = (
            "You are a Data Science Auditor.\n"
            "Analyze the outlier row context below. Hypothesize a logical business or data quality reason for the anomaly.\n"
            f"Focus on the column '{num_col}' value relative to context columns (dates, categories, holidays, locations).\n"
            "Keep the explanation brief (1 sentence) and professional. Do not add boilerplate."
        )
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": json.dumps(row)}
                ],
                temperature=0.2,
                max_tokens=150
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating explanation: {e}"

    def explain_dataset(self, df: pd.DataFrame, num_col: str, threshold: float = 3.0) -> pd.DataFrame:
        """Finds outliers, validates context, queries OpenAI, and appends columns."""
        df = df.copy()
        
        is_outlier, passed_validation = find_zscore_outliers(df, num_col, threshold)
        df["Is_Outlier"] = is_outlier
        df["Outlier_Explanation"] = ""
        
        if not passed_validation:
            print("⚠️ Context warning: Dataset does not contain at least 2 context columns. AI explanation skipped.")
            df.loc[is_outlier, "Outlier_Explanation"] = "Insufficient context columns to generate AI explanation."
            return df
            
        for idx, row in df.iterrows():
            if df.at[idx, "Is_Outlier"]:
                explanation = self.explain_outlier_row(row.to_dict(), num_col)
                df.at[idx, "Outlier_Explanation"] = explanation
                
        return df

@click.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("--col", "-c", required=True, help="Numeric column to find outliers in.")
@click.option("--threshold", "-t", type=float, default=3.0, help="Z-score threshold limit.")
@click.option("--output", "-o", type=click.Path(), default="outliers_explained.csv", help="Clean dataset output path.")
def main(file, col, threshold, output):
    """Smart Outlier Explainer - Finds numeric outliers and generates contextual hypotheses."""
    click.echo(f"📂 Loading dataset: {file}...")
    df = pd.read_csv(file) if Path(file).suffix.lower() == ".csv" else pd.read_json(file)
    
    click.echo(f"⚙️ Running Z-score outlier detection (Threshold: {threshold})...")
    explainer = OutlierExplainer()
    result_df = explainer.explain_dataset(df, col, threshold)
    
    result_df.to_csv(output, index=False)
    click.secho(f"🎉 Analysis complete! Output saved to: {output}", fg="green", bold=True)

if __name__ == "__main__":
    main()
