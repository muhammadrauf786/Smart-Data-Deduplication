# Product Requirements Document (PRD)

**Project Title:** Day 065 - Smart Data Deduplication
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** CRM Managers, Data Engineers.

## 1. Executive Summary & Objective
Standard deduplication (`df.drop_duplicates()`) only works on exact matches. The "Smart Data Deduplication" tool handles "fuzzy" duplicates (e.g., "John Doe, 123 Main St" vs "J. Doe, 123 Main Street"). It uses lightweight local string distance metrics (Levenshtein) to find candidates and falls back to an LLM to confirm if two rows represent the exact same real-world entity.

## 2. Core Features & Capabilities
- **Fuzzy Blocking:** Uses `recordlinkage` or `FuzzyWuzzy` to group potential duplicates before calling the AI, saving tokens.
- **Entity Resolution:** The LLM evaluates a pair of rows and returns a boolean `True/False` on whether they are duplicates.
- **Survivorship Rules:** Allows the user to specify which row "survives" (e.g., "Keep the row with the most recent Last_Login date").

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Deduplication Pipeline.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`, `thefuzz`.

### 3.1 Required Directory Structure
```text
Day_065_Smart_Data_Deduplication/
├── Day_065_Smart_Data_Deduplication_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── fuzzy_blocker.py
│   └── ai_resolver.py
└── tests/
    ├── __init__.py
    └── test_dedupe.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "CRM Cleanup" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init data deduplication`.
  - **Commit 2:** Message: `Add fuzzy string matching for blocking`.
  - **Commit 3:** Message: `Add OpenAI resolution and survivorship rules`.

## 5. Security & Edge Cases
- **O(N^2) Complexity:** Comparing every row to every other row will crash the system. Fuzzy blocking is absolutely mandatory before LLM evaluation.
