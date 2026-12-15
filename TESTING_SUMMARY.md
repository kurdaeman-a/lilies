# Project Testing Summary (P9)

## 1. Test Results
- **Tests run:** 8
- **Tests passed:** 8
- **Tests failed (initial run during defect discovery):** 1 (`test_negative_limit_error`)
- **Tests failed (after fix):** 0

## 2. Defects Found & Status
- **Defects found:** 1 (Issue #19: `get_trending_items` did not reject negative limit)
- **Defects fixed:** 1 (Fixed in commit `dbb00aa` with `Fixes #19`)
- **Defects still open:** 0

## 3. What These Results Show
Initial unit testing for user story CS-05 (Trending Section) passed 5 core tests (valid sorting, error handling, minimum boundary, default limit, and parameterised limits) as well as 2 teammate module tests via a reviewed and merged pull request. A new boundary/error test for negative limits failed as expected, revealing that negative limits were silently accepted by Python list slicing. The defect was logged as GitHub Issue #19, fixed by adding validation in `trending.py`, and verified by re-running the entire suite (8/8 passing).
