# Expense Tracker CLI

A command-line expense tracking application built with Python and SQLite. The application allows multiple users to securely manage their personal expenses while storing data in a structured relational database.

## Features

* Multi-user support with user registration and login.
* Prevents duplicate usernames using database constraints.
* Add expenses with an amount and category.
* View all expenses associated with the logged-in user.
* View all registered users.
* Delete a user account (associated expenses are removed automatically through database cascading).
* Input validation for usernames, menu selections, and expense amounts.
* Uses parameterized SQL queries to prevent SQL injection.
* Stores data using SQLite for reliable and efficient data management.

## Technologies Used

* Python 3
* SQLite3

## Project Structure

```text
.
├── main.py
├── database.py
├── services.py
├── manager.py
├── interface.py
└── README.md
```

## How to Run

1. Clone the repository.
2. Navigate to the project directory.
3. Run:

```bash
python main.py
```

The application will automatically create the required SQLite database and tables if they do not already exist.

## Learning Objectives

This project was built to practice:

* SQLite database design
* CRUD (Create, Read, Update, Delete) operations
* Relational database concepts
* Foreign keys and cascading deletes
* Parameterized SQL queries
* Object-oriented programming in Python
* Project organization and modular code structure
* Input validation and error handling

## Future Improvements

* Update existing expenses
* Search and filter expenses
* Monthly and category-wise expense reports
* Budget limits and spending analysis
* Export expense data to CSV
* Password-based authentication
* Unit tests
* Graphical user interface (GUI) or web interface

## License

This project is intended for learning and educational purposes.
