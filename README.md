# Smart Data Deduplication: Fuzzy Duplicates, Honest Limits

A command line sketch that nominates fuzzy duplicate pairs in a pandas table, asks a language model to confirm same entity, and deletes one row per confirmed pair under a survivorship rule.

Write-up with honest limits: https://muhammadrauf.com/smart-data-deduplication-fuzzy-duplicates-pandas/

## Honest scope

- Credit: two stage entity resolution shape, configurable threshold, empty names skipped, temperature 0.1, JSON mode, client built once.
- Candidate stage compares every pair of rows, no blocking groups, quadratic at CRM scale. Only one column nominates, address, email and phone never vote. Threshold unvalidated: above 100 nominates nothing, negative nominates strangers, verified. Empty and missing names skipped and uncounted.
- Without an API key the mock resolver merges any two names containing Doe, verified John Doe and Jane Doe merged while a non Doe duplicate pair survives. Warning in terminal, no marker in output file.
- Model confidence requested then discarded, never thresholded or logged. Reply boolean unvalidated: string false is truthy and deletes a row, verified. Provider failure keeps duplicates under a success celebration, verified. Whole rows sent to provider unredacted. Timestamp value crashes outside the error handler, verified. Missing values serialise as bare NaN.
- Survivorship deletes whole rows and never merges fields, verified email kept while phone deleted with its row. Completeness counts only true missing values, empty strings outrank real values, verified. Most recent login rule from the plan not implemented. Duplicate index labels crash, verified. Dropped rows, pairs, scores and decisions unrecorded. Output can overwrite input.
- The single test cannot import the module as committed, verified, and its flow test exercises the Doe mock. README and licence were empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Data-Deduplication.git
cd Smart-Data-Deduplication
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.ai_resolver customers.csv --col Name --threshold 70 --survivorship completeness --output deduplicated.csv
```

## Usage

Treat the output as a proposal, not a migration source. Keep the original export, diff row counts, and spot check same surname customers and complementary fields before deleting anything upstream.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. Blocker and deduplication flow executed directly with pandas and stubbed dependencies covering mock merging of same surname different people, non Doe duplicates surviving, complementary field loss, empty string completeness, empty and missing names, threshold extremes, missing key column, duplicate index crash, string false reply truthiness, timestamp serialisation crash, provider failure keeping duplicates, and test import failure. Existing test suite not run, pytest, thefuzz, the model library and dotenv are not installed. No live model called.

## Build order

1. Add real blocking groups and a row count guard.
2. Nominate on name plus email, phone or postcode signals.
3. Stop or report only when no API key is configured.
4. Validate the reply boolean and enforce a confidence floor.
5. Send uncertain pairs to a human review queue.
6. Merge survivor fields into a golden record.
7. Implement recency survivorship and count empty strings.
8. Record dropped rows, pairs, scores and rule applied.
9. Handle duplicate index labels and missing columns loudly.
10. Fix the test import and test deletion safety paths.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep deletion behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
