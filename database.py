"""
Database layer for Todo application.
Handles all SQLite database operations.
"""

import sqlite3
from datetime import datetime
from typing import List, Dict, Optional


DB_NAME = "todos.db"


def get_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn


def init_db():
    """Initialize the database and create tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()


def insert_todo(task: str) -> int:
    """
    Insert a new todo into the database.
    
    Args:
        task: The todo task description
        
    Returns:
        The ID of the newly created todo
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO todos (task, completed) VALUES (?, ?)",
        (task, 0)
    )
    
    todo_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return todo_id


def fetch_all_todos() -> List[Dict]:
    """
    Fetch all todos from the database.
    
    Returns:
        List of todo dictionaries
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM todos ORDER BY created_at DESC")
    rows = cursor.fetchall()
    
    conn.close()
    
    # Convert Row objects to dictionaries
    todos = [dict(row) for row in rows]
    return todos


def update_todo_status(todo_id: int, completed: bool) -> bool:
    """
    Update the completion status of a todo.
    
    Args:
        todo_id: The ID of the todo to update
        completed: The new completion status
        
    Returns:
        True if update was successful, False otherwise
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE todos SET completed = ? WHERE id = ?",
        (1 if completed else 0, todo_id)
    )
    
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    
    return rows_affected > 0


def delete_todo_by_id(todo_id: int) -> bool:
    """
    Delete a todo from the database.
    
    Args:
        todo_id: The ID of the todo to delete
        
    Returns:
        True if deletion was successful, False otherwise
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    
    return rows_affected > 0
