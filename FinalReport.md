# Penny Final Report

## Milestone 8: Final Report Submission

## Project Title
Penny - An Expense Tracker for College Students

## Team Members
- Claudia Vargas
- Layce Smith
- Miles Devine

## Required Links

- Project tracker (instructor can access): [Trello Board](https://trello.com/b/lYcot71x)
- Version control repository (instructors have access): [GitHub Repo](https://github.com/Dan1731/ExpenseTracker)
- 5-minute customer demo video: [Demo Video] <video src="/video2994686868 (2).mp4" width="600" controls></video>

## Installing and using Penny

1) Start by cloning the repository so that you have your own local copy.
2) Once you have your local copy, run the set-up script using the command `source ./setup.sh`. This will create a virtual environment if one does not exist and use pip to install all of the necessary dependencies.
3) Next, from the home directory, run the app using the command `flask run`.
4) Now that the app is running, go ahead and create an account. Make sure that you choose a strong password.
5) Once you are signed in you are ready to start adding and tracking your expenses. Remember to sign out when you're done!

## Repository Readiness

All team members have verified that their latest work is pushed to the remote repository.

The repository contains the following required files and assets:

- README.md
- MVP.md
- WEEKLY_STATUS.md
- PAGE_TESTING.md
- SQL_TESTING.md
- FINAL_REPORT.md
- Project presentation files from the Presentation Milestone (Milestone_7.pptx)
- Video of demo
- Source code (Flask routes, Jinja templates, CSS/JavaScript, Flask-SQLAlchemy models)
- Database schema (ExpenseTracker.sql) and test-data script (seed_db.py)
- Test cases (unit tests in the Tests folder)
- Environment setup files (requirements.txt, setup.sh)

## Final Status Report

### What We Completed
- Working MVP including:
  - User registration and login, with validation and hashed passwords
  - Session-based login tracking and logout
  - Add, edit, delete and copy expenses (title, description, amount, category, date)
  - Predefined expense categories plus user-created custom categories
  - Expense Table with summary cards (Total Expenses, Transactions, Largest Expense), search by title, and category and date filters
  - Spending Dashboard with Plotly bar and pie charts of expenses by category, built per request for the logged-in user, with date, category and amount filters
  - User Profile page with editable first name, last name and email
- Side navigation panel linking every page
- Flask backend organized into Blueprints (login, add expense, profile, dashboard)
- SQLite database through Flask-SQLAlchemy, with a Faker-based seed script for test data
- Unit tests for sign-up validation, logout, the profile page and expense table calculations
- Project presentation slides and a customer-facing demo video

### What We Were in the Middle of Implementing
- Polishing the dashboard charts
- Scoping the Expense Table to the logged-in user (see Known Problems)
- Expanding unit tests for expense filters (date range, category, last seven days) and for create, edit and delete

### What We Planned for the Future
- Expense sorting
- Monthly spending summaries
- Income tracking and categorization
- Debt management features
- Social features to make building money habits more engaging
- Password reset

### Known Problems and Limitations

- The Expense Table (/expenses) is not scoped to the logged-in user. When a user logs in, the table shows expenses that belong to other accounts.
- Tests/test_profile.py is incomplete on main and fails to load; the other 25 tests pass.
- SQLite is suitable for the MVP but would need replacing for many concurrent users.
- Small categories appear as crowded slices in the dashboard pie chart.

## System Overview

- Frontend: Jinja HTML templates, CSS and JavaScript
- Backend: Flask (Python), organized into Blueprints
- Database: SQLite through Flask-SQLAlchemy
- Visualizations: Plotly and pandas, rendered server-side and embedded in the dashboard template

## Pages That Access Database Information

- Sign In / Sign Up: users
- Expense Table: expense_trans, expense_cats
- Add Expense / Edit Expense: users, expense_cats, expense_trans
- Add Category: users, expense_cats
- Dashboard: users, expense_cats, expense_trans
- User Profile: users

## Page Data Access Tests (High-Level)
 
### Use case name
Expense Table loads only the logged-in user's expenses
 
### Description
Verify the Expense Table and its summary cards (Total Expenses, Transactions, Largest Expense) include only expenses that belong to the logged-in user.
 
### Pre-conditions
- At least two user accounts exist
- Another user has at least one expense
- The test user is logged in
  
### Test steps
1. Log in as the test user
2. Navigate to the Expense Table (`/expenses`)
3. Observe the summary cards and the Expense Items list
4. Compare against the test user's expenses in the database

### Expected result
- Expense Items list includes only the test user's expenses
- Summary cards are calculated from only the test user's expenses
- No expenses belonging to other users appear
  
### Actual result
- Expense Table shows three expenses (Groceries $49.87, Rent $3,200.00, Rent $3,200.00; Total Expenses $6,449.87) that belong to another account, not the logged-in user
  
### Status
Fail


## Reflection

This project provided hands-on experience planning, building, testing and presenting a full-stack web application as a team.

Key takeaways:
- Scope control matters. Keeping the MVP small kept the project shippable, and features like sorting and income tracking stayed in the backlog.
- Research before committing to a tool pays off. We ruled out Tableau because it couldn't easily limit each user to their own data, and chose Plotly charts built in a Flask route instead.
- Frequent merging needs care. A few files and lines were dropped during merges and had to be restored, so smaller commits and reviewing diffs before pushing would have helped.
- Data isolation has to be checked on every page. Building the session check once in the app file helped, but each query still has to filter by the user.
- Weekly check-ins kept progress steady. When we skipped the Thanksgiving meeting, email updates kept work moving, but next steps were harder to agree on.
- Writing tests as features finish is easier than adding them at the end.
