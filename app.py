"""
Streamlit UI for Todo Application.
This file contains ONLY UI-related code.
All business logic is handled by todo_service.py
"""

import streamlit as st
import todo_service


# Page configuration
st.set_page_config(
    page_title="Todo List App",
    page_icon="✅",
    layout="centered"
)


# Initialize the database on first run
todo_service.initialize()


# Header
st.title("📝 Todo List Application")
st.markdown("---")


# Add new todo section
st.subheader("➕ Add New Todo")

with st.form("add_todo_form", clear_on_submit=True):
    new_task = st.text_input("Enter a new task:", placeholder="e.g., Buy groceries")
    submit_button = st.form_submit_button("Add Todo")
    
    if submit_button:
        result = todo_service.create_todo(new_task)
        if result["success"]:
            st.success(result["message"])
            st.rerun()
        else:
            st.error(result["message"])


st.markdown("---")


# Filter section
st.subheader("📋 Your Todos")

# Initialize filter type in session state
if "filter_type" not in st.session_state:
    st.session_state.filter_type = "all"

col1, col2, col3, col4 = st.columns([1, 1, 1, 2])

with col1:
    if st.button("All", use_container_width=True, type="primary" if st.session_state.filter_type == "all" else "secondary"):
        st.session_state.filter_type = "all"
        st.rerun()
with col2:
    if st.button("Active", use_container_width=True, type="primary" if st.session_state.filter_type == "active" else "secondary"):
        st.session_state.filter_type = "active"
        st.rerun()
with col3:
    if st.button("Completed", use_container_width=True, type="primary" if st.session_state.filter_type == "completed" else "secondary"):
        st.session_state.filter_type = "completed"
        st.rerun()


# Get filtered todos
todos = todo_service.get_filtered_todos(st.session_state.filter_type)


# Display statistics
stats = todo_service.get_todo_stats()
st.info(f"📊 Total: {stats['total']} | ✏️ Active: {stats['active']} | ✅ Completed: {stats['completed']}")


# Display todos
if not todos:
    # Context-aware empty state messages
    if st.session_state.filter_type == "all":
        st.info("📝 No todos yet. Add some tasks to get started!")
    elif st.session_state.filter_type == "active":
        if stats['total'] == 0:
            st.info("📝 No todos yet. Add some tasks to get started!")
        else:
            st.success("🎉 All tasks completed! Great job!")
    elif st.session_state.filter_type == "completed":
        if stats['total'] == 0:
            st.info("📝 No todos yet. Add some tasks to get started!")
        else:
            st.info("📋 No completed todos yet. Start checking off your tasks!")
else:
    for todo in todos:
        col1, col2, col3 = st.columns([0.5, 3, 0.7])
        
        with col1:
            # Checkbox for completion status
            is_completed = bool(todo["completed"])
            checkbox_key = f"checkbox_{todo['id']}"
            
            if st.checkbox("Mark as complete", value=is_completed, key=checkbox_key, label_visibility="collapsed"):
                if not is_completed:
                    # Just toggled to completed
                    result = todo_service.toggle_todo_completion(todo["id"], is_completed)
                    if result["success"]:
                        st.rerun()
            else:
                if is_completed:
                    # Just toggled to active
                    result = todo_service.toggle_todo_completion(todo["id"], is_completed)
                    if result["success"]:
                        st.rerun()
        
        with col2:
            # Display task text (strikethrough if completed)
            if todo["completed"]:
                st.markdown(f"~~{todo['task']}~~")
            else:
                st.markdown(todo['task'])
        
        with col3:
            # Delete button
            if st.button("🗑️", key=f"delete_{todo['id']}", use_container_width=True):
                result = todo_service.remove_todo(todo["id"])
                if result["success"]:
                    st.success(result["message"])
                    st.rerun()
                else:
                    st.error(result["message"])


# Footer
st.markdown("---")
st.caption("Built with Streamlit 🎈 and SQLite 💾")
