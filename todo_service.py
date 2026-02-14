"""
Business logic layer for Todo application.
Handles application logic, validation, and data transformations.
"""

from typing import List, Dict, Optional
import database


def initialize():
    """Initialize the application by setting up the database."""
    database.init_db()


def create_todo(task: str) -> Dict[str, any]:
    """
    Create a new todo item.
    
    Args:
        task: The todo task description
        
    Returns:
        Dictionary with success status and message or todo_id
    """
    # Validate input
    if not task or not task.strip():
        return {
            "success": False,
            "message": "Task cannot be empty"
        }
    
    # Clean the task
    task = task.strip()
    
    if len(task) > 500:
        return {
            "success": False,
            "message": "Task is too long (max 500 characters)"
        }
    
    # Insert into database
    try:
        todo_id = database.insert_todo(task)
        return {
            "success": True,
            "message": "Todo created successfully",
            "todo_id": todo_id
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error creating todo: {str(e)}"
        }


def get_todos() -> List[Dict]:
    """
    Get all todos from the database.
    
    Returns:
        List of todo dictionaries
    """
    try:
        todos = database.fetch_all_todos()
        return todos
    except Exception as e:
        print(f"Error fetching todos: {e}")
        return []


def get_filtered_todos(filter_type: str = "all") -> List[Dict]:
    """
    Get filtered todos based on completion status.
    
    Args:
        filter_type: "all", "active", or "completed"
        
    Returns:
        List of filtered todo dictionaries
    """
    todos = get_todos()
    
    if filter_type == "active":
        return [todo for todo in todos if todo["completed"] == 0]
    elif filter_type == "completed":
        return [todo for todo in todos if todo["completed"] == 1]
    else:  # "all"
        return todos


def toggle_todo_completion(todo_id: int, current_status: bool) -> Dict[str, any]:
    """
    Toggle the completion status of a todo.
    
    Args:
        todo_id: The ID of the todo to toggle
        current_status: The current completion status
        
    Returns:
        Dictionary with success status and message
    """
    try:
        new_status = not current_status
        success = database.update_todo_status(todo_id, new_status)
        
        if success:
            return {
                "success": True,
                "message": "Todo status updated"
            }
        else:
            return {
                "success": False,
                "message": "Todo not found"
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error updating todo: {str(e)}"
        }


def remove_todo(todo_id: int) -> Dict[str, any]:
    """
    Remove a todo from the database.
    
    Args:
        todo_id: The ID of the todo to remove
        
    Returns:
        Dictionary with success status and message
    """
    try:
        success = database.delete_todo_by_id(todo_id)
        
        if success:
            return {
                "success": True,
                "message": "Todo deleted successfully"
            }
        else:
            return {
                "success": False,
                "message": "Todo not found"
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error deleting todo: {str(e)}"
        }


def get_todo_stats() -> Dict[str, int]:
    """
    Get statistics about todos.
    
    Returns:
        Dictionary with total, active, and completed counts
    """
    todos = get_todos()
    
    return {
        "total": len(todos),
        "active": len([t for t in todos if t["completed"] == 0]),
        "completed": len([t for t in todos if t["completed"] == 1])
    }
