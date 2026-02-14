# 📝 Todo List Application

A simple and elegant todo list application built with **Streamlit** for the web interface and **SQLite** for local data persistence.

## 🎯 Features

- ✅ Create new todos
- 📋 View all todos
- ✔️ Mark todos as complete/incomplete
- 🗑️ Delete todos
- 🔍 Filter by status (All, Active, Completed)
- 💾 Data persists locally in SQLite database
- 📊 Real-time statistics display

## 🏗️ Architecture

The project follows a clean three-layer architecture:

- **`app.py`** - Streamlit UI layer (presentation only)
- **`todo_service.py`** - Business logic layer (validation, transformations)
- **`database.py`** - Data access layer (SQLite operations)

## 📦 Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## 🚀 Installation

1. **Clone or download this project**

2. **Navigate to the project directory:**
   ```bash
   cd K-python-project
   ```

3. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment:**
   
   - **On macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```
   
   - **On Windows (Command Prompt):**
     ```bash
     venv\Scripts\activate
     ```
   
   - **On Windows (PowerShell):**
     ```bash
     venv\Scripts\Activate.ps1
     ```
     
     *Note: If you get a permission error on PowerShell, run this first:*
     ```bash
     Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
     ```

5. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Running the Application

**Make sure your virtual environment is activated first!**

Run the following command in your terminal:

```bash
streamlit run app.py
```

The application will open automatically in your default web browser at `http://localhost:8501`

## 📖 Usage

1. **Add a Todo**: Enter your task in the input field and click "Add Todo"
2. **Mark Complete**: Click the checkbox next to a todo to toggle its completion status
3. **Delete Todo**: Click the 🗑️ button to remove a todo
4. **Filter Todos**: Use the "All", "Active", or "Completed" buttons to filter your view
5. **View Statistics**: See real-time counts of total, active, and completed todos

## 💾 Database

- The application uses SQLite, a file-based database
- Database file (`todos.db`) is created automatically in the project directory
- All data is stored locally on your machine
- No internet connection required

### 🔍 Viewing the Database

You can inspect the database directly using SQLite command-line tools:

1. **Open the database:**
   ```bash
   sqlite3 todos.db
   ```

2. **Useful SQLite commands:**
   ```sql
   .tables                     -- List all tables
   .schema todos              -- Show table structure
   SELECT * FROM todos;       -- View all todos
   SELECT * FROM todos WHERE completed = 1;  -- View completed todos
   SELECT COUNT(*) FROM todos;               -- Count total todos
   .exit                      -- Exit sqlite3
   ```

3. **Alternative: Use a GUI tool**
   - Download [DB Browser for SQLite](https://sqlitebrowser.org/) for a visual interface
   - Or install a VS Code extension like "SQLite Viewer"

## 📁 Project Structure

```
K-python-project/
├── app.py              # Streamlit UI (presentation layer)
├── todo_service.py     # Business logic layer
├── database.py         # Database operations layer
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore file
├── README.md          # This file
├── venv/              # Virtual environment (not committed)
└── todos.db           # SQLite database (created automatically)
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Database**: SQLite3 (built into Python)
- **Language**: Python 3.7+

## 🧹 Maintenance

To reset the application and delete all todos, simply delete the `todos.db` file from the project directory. The database will be recreated when you run the application again.

## 📝 License

This project is open source and available for personal and educational use.

## 🤝 Contributing

Feel free to fork this project and customize it for your needs!

---

Built with ❤️ using Streamlit and SQLite
