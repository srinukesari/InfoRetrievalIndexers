## Quick Start
1) Copy data to `Reuters21578/`
2) (Optional) Create venv:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3) Install Dependencies:
   ```
   pip install -r requirements.txt
   ```
4) Run everything:
   ```
   python3 main.py
   ```
5) Query interactively:
   ```
   python3 modules/query_cli.py
   ```


## Detailed flow:
Reuters Indexing and Query System

This project implements three types of indexers - Naive Indexer, SPIMI Indexer, and Compressed Indexer - along with an interactive query CLI for searching over the Reuters-21578 dataset.

## FOLDER SETUP

1. Dataset Placement
* Place the Reuters-21578 dataset inside a folder named "reuters21578".
* Ensure all .sgml files are directly inside this folder (not in subfolders) to avoid path issues.

2. Project Structure
Your root directory should contain the following folders:
modules/
Results/
reuters21578/
All indexer scripts (Naive_indexer.py, SPIMI_indexer.py, etc.) should be in the root directory.

### RUNNING THE INDEXERS

1. Naive Indexer
Command:
python3 Naive_indexer.py
* Displays the processing steps and statistics of the Naive Indexer.
* Runs sample test queries automatically.
* Saves the generated index postings to: Results/naive_index.json

2. SPIMI Indexer
Command:
```
python3 SPIMI_indexer.py
```
* Displays SPIMI Indexer processing and statistics.
* Runs sample test queries automatically.

3. Compressed Indexer Comparison
Command:
```
python3 Compressed_Indexer.py
```
* Displays a comparison table between the Compressed Indexer and the Naive Indexer.
* Shows compression ratios and performance results.

### INTERACTIVE QUERY CLI

To launch the interactive query interface:
```
python3 query_cli.py
```

* This provides a CLI interface for:
    Single-term queries
    AND queries
    Challenge queries

The results of challenge queries are saved in:
Results/challenge_query_result.txt

### RUNNING BOTH INDEXERS TOGETHER

To execute both the Naive and SPIMI Indexers simultaneously:
```
python3 main.py
```

This runs both indexers and stores their results in the Results folder.

## IMPORTANT NOTES

Before running query_cli.py:

Ensure both Naive and SPIMI index results have been generated using:
```
python3 main.py
```

* Verify that the following files in the Results folder are not empty:
    Results/naive_index.json
    Results/spimi_index.json


EXAMPLE WORKFLOW

Step 1: Generate indexes
```
python3 main.py
```

Step 2: Run interactive query search
```
python3 query_cli.py
```

Step 3: View results
```
cat Results/challenge_query_result.txt
```

# NOTES

* Make sure Python 3 is installed.
* Verify that the Reuters dataset and all required directories are correctly placed before running any script.
* The console will display progress and statistics during execution.