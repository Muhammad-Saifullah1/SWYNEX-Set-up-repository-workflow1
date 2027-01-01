# SWYNEX Task 01: Repository Workflow

## Workflow
```mermaid
flowchart TD
  A[feature/* branch] -->|Pull Request| B{CI: validate}
  B -->|pass| C[develop]
  B -->|fail| X[Merge blocked]
  C -->|Pull Request| D{CI: validate}
  D -->|pass| E[main, protected]
  D -->|fail| X
  E --> F[Tag v1.0]
```

## Inputs
`data/practice-data.csv`: 24 synthetic records. Fields: run_id (text id), stage, status, duration_seconds (seconds), version.

## Assumptions (chosen by me, not given in the brief)
1. All five columns are required and no value may be empty.
2. run_id is unique.
3. duration_seconds is a whole number, 0 or more.

## Setup
1. Use a public GitHub sandbox repository with Python 3.
2. Run locally: `python validate.py data/practice-data.csv`
3. Protect `main`: require a pull request, require the `validate` check, do not allow bypassing.

## Limitations
- stage and status values are not restricted.
- Approvals are not required because this is a single-person repository.

## Evidence
See `validation.csv` and the `evidence/` folder.

## Original to output
Input: `data/practice-data.csv` (24 records, not modified on main).
Process: every pull request runs `validate.py` through GitHub Actions.
Output: PASS or FAIL status that allows or blocks the merge.
