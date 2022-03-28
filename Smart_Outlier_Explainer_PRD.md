# Product Requirements Document (PRD)

**Project Title:** Day 071 - Smart Outlier Explainer
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Financial Controllers, Data Scientists.

## 1. Executive Summary & Objective
Finding an outlier is easy (e.g., standard deviation > 3). *Explaining* an outlier is hard. The "Smart Outlier Explainer" uses standard Pandas/SciPy methods to flag numeric outliers in a dataset, and then passes the *entire row context* to an LLM to generate a human-readable hypothesis for *why* the outlier occurred (e.g., "Sales spiked 400% on Nov 24, likely due to Black Friday").

## 2. Core Features & Capabilities
- **Z-Score Detection:** Uses standard robust statistics to find numeric anomalies.
- **Contextual Hypothesis:** The AI reads the surrounding columns (Date, Category, Location) to formulate a reason for the spike/drop.
- **Flagging Column:** Appends `Is_Outlier` (Boolean) and `Outlier_Explanation` (String) to the dataframe.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Statistical detection + AI augmentation.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`, `scipy`.

### 3.1 Required Directory Structure
```text
Day_071_Smart_Outlier_Explainer/
├── Day_071_Smart_Outlier_Explainer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── stat_detector.py
│   └── ai_explainer.py
└── tests/
    ├── __init__.py
    └── test_outliers.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Finance/Analytics" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup Outlier Explainer`.
  - **Commit 2:** Message: `Add Z-score calculation`.
  - **Commit 3:** Message: `Implement LLM hypothesis generation`.

## 5. Security & Edge Cases
- **Data Sparsity:** If the dataset lacks context columns (e.g., just a single column of numbers), the AI cannot generate a hypothesis. The script must validate that at least 2 other categorical/date columns exist before calling the API.
