# Task 1: Black-Box Test Cases

**User Story ID:** `CS-05`  
**User Story:** As a customer, I want to see the trending section.

## Partition & Boundary Test Cases

| Test ID | Story ID | Test Type                       | Input / Scenario                          | Expected Output                                                          |
| :------ | :------- | :------------------------------ | :---------------------------------------- | :----------------------------------------------------------------------- |
| TC-01   | CS-05    | Partition (Valid)               | 3+ items with different popularity scores | Items displayed sorted from highest popularity to lowest                 |
| TC-02   | CS-05    | Partition (Invalid)             | Database returns `None` / no items        | Friendly message "No trending items available" (or error handled safely) |
| TC-03   | CS-05    | Boundary (Minimum)              | Exactly 1 item in database                | Displays that 1 item without errors                                      |
| TC-04   | CS-05    | Boundary (Default Limit)        | Exactly 10 items in database              | Displays all 10 items                                                    |
| TC-05   | CS-05    | Boundary (Maximum / Over Limit) | 20 items in database (limit = 10)         | Displays only the top 10 most popular items                              |
| TC-06   | CS-05    | Boundary (Custom Limit)         | 20 items with limit set to 5 / 10 / 15    | Displays exactly 5 / 10 / 15 items respectively                          |
