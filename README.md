# Smart Outlier Explainer: Flag and Explain, Honest Limits

A command line sketch that flags numeric outliers in one pandas column with z-scores, checks that at least two context columns exist, then asks a language model for a one sentence hypothesis per flagged row and appends Is_Outlier and Outlier_Explanation columns.

Write-up with honest limits: https://muhammadrauf.com/smart-outlier-explainer-outlier-detection-pandas/

## Honest scope

- Credit: context gate implemented and model skipped without it, insufficient context message instead of an invented story, original rows preserved, low temperature, one sentence request, token cap, mock explanation labels itself as mock.
- Plain z-scores are not robust: the outlier inflates the mean and standard deviation used to judge it. Verified, ten rows with a value of 100 among values near 10 flag nothing at the default threshold of three, because no z-score in ten rows can exceed three. Verified, 100 and 110 together mask each other and only 110 flags.
- Constant and infinite columns flag nothing silently, verified. Threshold zero, negative and NaN are unvalidated, verified.
- Context gate counts any two text columns: two constant columns pass, all missing columns pass, an email and notes pair passes, a previous run output column counts, all verified. Numeric coded store and category columns fail, verified.
- The whole row is sent to the model, email and free text notes included, verified in a captured payload, with no allowlist, redaction or privacy notice. Baseline statistics never travel: no mean, median, z-score, threshold or direction, so the hypothesis is a fluent guess. One sentence is requested, not enforced, verified.
- Mock calls a low outlier high value, verified. Provider and JSON encoding errors become explanation text, verified. Identical outlier rows are billed repeatedly with no cap, cache, timeout or retry, verified three rows three calls.
- Duplicate index labels crash the row loop, verified. A missing target column writes success output with a misleading context warning, verified. A text target column crashes in scoring, verified.
- The single test uses threshold two instead of the default and asserts identity against True on a NumPy boolean, which fails on correct detection, verified manually. Licence file was empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Outlier-Explainer.git
cd Smart-Outlier-Explainer
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.ai_explainer sales.csv --col Sales --threshold 3
```

## Usage

Use it to brainstorm hypotheses for review, never as an unexamined finding in a finance file. Check the sample size against the threshold, confirm flagged counts yourself, and treat every explanation as a guess until the underlying rows and peer groups prove it.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. Detector executed directly with pandas and SciPy across ten and eleven row samples, masking pairs, constant, infinite and missing values, threshold edges, missing and text columns, and constant, all missing, email and numeric coded context shapes. Explainer executed with stubbed dependencies covering the low outlier mock, missing column, context gate shapes including a previous output column, duplicate index crash, a captured whole row payload, provider error, empty reply, timestamp and missing value encoding errors, and three identical outliers making three calls. Existing test suite not run, pytest, click, dotenv and the model library are not installed, and its identity assertion was checked manually. No live model called.

## Build order

1. Use median and MAD, or IQR fences, for detection.
2. Warn when sample size makes the threshold impossible.
3. Report scanned, flagged, mock, model and error counts.
4. Validate threshold, column exists, column numeric.
5. Count real context: parsed dates, varying categories.
6. Send baseline stats and peer comparison, not the whole row.
7. Allowlist context columns, redact emails and notes.
8. Require evidence, direction, confidence and alternatives.
9. Cap, cache and deduplicate explanation calls.
10. Fix duplicate index handling and the single test.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
