<div align="center">

<img src="./assets/hero-banner.svg" alt="Daily To-Do List Manager Animated Banner" width="100%" />

<br />

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-10B981?style=for-the-badge&logo=checkmarx&logoColor=white)](#-getting-started)
[![Storage](https://img.shields.io/badge/Storage-JSON%20Persistence-818CF8?style=for-the-badge&logo=json&logoColor=white)](#-data-model--json-schema)
[![Architecture](https://img.shields.io/badge/Operations-Full%20CRUD%20CLI-38BDF8?style=for-the-badge&logo=gnubash&logoColor=white)](#-crud-operations-mapping)
[![Author](https://img.shields.io/badge/Author-Ranithu%20Dewage-F59E0B?style=for-the-badge&logo=github&logoColor=white)](https://github.com/RanithuDewage)

<p align="center">
  <a href="#-overview">Overview</a> •
  <a href="#-live-cli-preview">Live Preview</a> •
  <a href="#-key-features">Key Features</a> •
  <a href="#-system-architecture--data-flow">Architecture</a> •
  <a href="#-crud-operations-mapping">CRUD Mapping</a> •
  <a href="#-getting-started">Getting Started</a> •
  <a href="#-technical-function-reference">API Reference</a> •
  <a href="#-sample-cli-sessions">Sample Output</a>
</p>

</div>

---

## 📖 Overview

**Daily To-Do List Manager** is a lightweight, fast, and crash-resilient command-line task management application written purely in **Python 3** with **zero third-party dependencies**.

Designed with clean modular functions and defensive input handling, this project demonstrates core software engineering fundamentals in Python:
- **Structured In-Memory State (`list[dict]`)**: Organizing ordered records with rich key-value metadata.
- **Complete CRUD Lifecycle**: Seamless **Create**, **Read**, **Update**, and **Delete** workflows via an intuitive numbered menu (`1–7`).
- **Automatic File Persistence (`tasks.json`)**: Instant UTF-8 JSON serialization after every state mutation so zero work is lost across sessions.
- **Real-Time Progress Analytics**: Dynamic calculation of total, completed, and pending tasks alongside live completion percentages.

---

## 🎬 Live CLI Preview

<div align="center">
  <img src="./assets/terminal-demo.svg" alt="Animated Terminal Session Preview" width="96%" />
</div>

---

## ✨ Key Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>📝 Smart Task Creation</h3>
      <p>Create tasks with custom descriptions, priority levels (<code>High</code>, <code>Medium</code>, <code>Low</code>), and user-defined categories (<code>Study</code>, <code>Project</code>, <code>Personal</code>, or default <code>General</code>) with automatic unique ID generation and timestamps.</p>
    </td>
    <td width="50%" valign="top">
      <h3>📊 Formatted Tabular Dashboard</h3>
      <p>Displays tasks in a clean 94-column aligned CLI table featuring <code>[Done]</code> / <code>[Pending]</code> badges, smart ellipsis truncation for long titles, and an instant completion percentage bar summary.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🔍 Instant Status Filtering</h3>
      <p>Switch effortlessly between viewing your complete task history (Option <code>2</code>) or focusing exclusively on actionable <code>Pending</code> tasks (Option <code>3</code>).</p>
    </td>
    <td width="50%" valign="top">
      <h3>✏️ Non-Destructive In-Place Editing</h3>
      <p>Update a task's description, priority tier, or category individually—simply press <code>Enter</code> on any prompt to preserve its existing value without retyping.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🛡️ Safe Deletion &amp; Input Guards</h3>
      <p>Prevents accidental data loss with an explicit <code>(y/n)</code> confirmation prompt before deleting tasks, backed by <code>ValueError</code> guards on all numeric ID inputs.</p>
    </td>
    <td width="50%" valign="top">
      <h3>💾 Auto-Synced JSON Persistence</h3>
      <p>Automatically loads tasks on startup and writes formatted UTF-8 JSON (<code>indent=4</code>) on every add, complete, edit, or delete—with graceful recovery if <code>tasks.json</code> is missing or malformed.</p>
    </td>
  </tr>
</table>

---

## 🏗️ System Architecture & Data Flow

<div align="center">
  <img src="./assets/crud-architecture.svg" alt="Animated CRUD Architecture Pipeline" width="96%" />
</div>

### Application Execution Flow

```mermaid
flowchart TD
    Start(["🚀 Launch python todo_app.py"]) --> Load["📂 load_tasks() from tasks.json"]
    Load --> Menu{"📋 Interactive Menu (1–7)"}

    Menu -->|"1: Add"| Add["➕ add_task()\nAssign auto ID + timestamp"]
    Menu -->|"2: View All"| ViewAll["📊 display_tasks(tasks)\nRender table + Progress %"]
    Menu -->|"3: Pending"| ViewPending["⏳ display_tasks(filter='Pending')\nFilter unfinished items"]
    Menu -->|"4: Complete"| Complete["✅ mark_task_completed()\nSet status = 'Completed'"]
    Menu -->|"5: Edit"| Edit["✏️ edit_task()\nModify title / priority / category"]
    Menu -->|"6: Delete"| Delete["🗑️ delete_task()\nConfirm (y/n) & pop item"]
    Menu -->|"7: Exit"| SaveExit["💾 save_tasks() & Exit"]

    Add --> Sync["💾 Auto-Sync to tasks.json"]
    Complete --> Sync
    Edit --> Sync
    Delete --> Sync

    Sync --> Menu
    ViewAll --> Menu
    ViewPending --> Menu
    SaveExit --> End(["👋 Goodbye!"])
```

### 🗂️ Data Model & JSON Schema

All tasks are held in memory as a Python `list` of `dict` objects and persisted directly to `tasks.json`:

```json
{
    "id": 1,
    "title": "Revise Linear Algebra lecture notes",
    "category": "Study",
    "priority": "High",
    "status": "Completed",
    "created_at": "2026-10-29 09:30"
}
```

| Field | Type | Constraints / Values | Description |
| :--- | :---: | :--- | :--- |
| `id` | `int` | Auto-increment (`max(id) + 1`) | Unique identifier resilient to intermediate deletions |
| `title` | `str` | Non-empty string | Actionable description of the task (auto-truncated at 36 chars in table view) |
| `category` | `str` | Default: `"General"` | Custom grouping tag (e.g., `Study`, `Project`, `Internship`, `Personal`) |
| `priority` | `str` | `"High"` \| `"Medium"` \| `"Low"` | Urgency tier selected via `1–3` (defaults to `"Medium"`) |
| `status` | `str` | `"Pending"` \| `"Completed"` | Lifecycle state of the task |
| `created_at` | `str` | `YYYY-MM-DD HH:MM` | Creation timestamp generated via `datetime.now()` |

---

## 🔄 CRUD Operations Mapping

| CRUD Pillar | Menu Option(s) | Handler Function(s) | Storage Behavior |
| :--- | :---: | :--- | :--- |
| **Create** | `1` | `add_task()`, `get_next_id()` | Appends new dictionary to `tasks` list and immediately calls `save_tasks()` |
| **Read** | Startup, `2`, `3` | `load_tasks()`, `display_tasks()` | Parses `tasks.json` on startup; renders full or filtered tabular views + live stats |
| **Update** | `4`, `5` | `mark_task_completed()`, `edit_task()` | Mutates `status`, `title`, `priority`, or `category` in-place and syncs to disk |
| **Delete** | `6` | `delete_task()` | Requests `(y/n)` confirmation, removes task via `tasks.pop(index)`, and updates `tasks.json` |

---

## 📁 Project Structure

```text
To-Do-List-App/
├── assets/
│   ├── hero-banner.svg         # Animated SVG hero header with live task card preview
│   ├── terminal-demo.svg       # Animated CLI walkthrough demonstration
│   ├── crud-architecture.svg   # Animated data-flow & persistence pipeline diagram
│   └── footer-wave.svg         # Animated SVG footer wave
├── .gitignore                  # Excludes __pycache__, virtualenvs, .env, Secrets & IDE files
├── README.md                   # Comprehensive project documentation
├── tasks.json                  # Persistent UTF-8 JSON datastore (pre-loaded with sample tasks)
└── todo_app.py                 # Core CLI application & CRUD logic (Python 3 stdlib)
```

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.8 or higher** installed on Windows, macOS, or Linux.
- **No external packages needed** — uses only Python's built-in `json`, `os`, and `datetime` modules.

### Installation & Execution

1. **Clone the repository**
   ```bash
   git clone https://github.com/RanithuDewage/To-Do-List-App.git
   ```

2. **Navigate into the project directory**
   ```bash
   cd To-Do-List-App
   ```

3. **Run the application**
   ```bash
   python todo_app.py
   ```

### 🎮 Interactive Menu Reference

| Key | Menu Action | What It Does |
| :-: | :--- | :--- |
| `1` | **Add a New Task** | Prompts for description, priority (`1` High, `2` Medium, `3` Low), and optional category |
| `2` | **View All Tasks** | Displays every task in a formatted table along with completion progress percentage |
| `3` | **View Pending Tasks Only** | Filters out completed items so you can focus strictly on remaining work |
| `4` | **Mark Task as Completed** | Shows current tasks and marks the chosen Task ID as `[Done]` |
| `5` | **Edit / Update a Task** | Updates description, priority, or category (press `Enter` to keep current field value) |
| `6` | **Delete a Task** | Prompts for Task ID and `(y/n)` confirmation before permanently deleting |
| `7` | **Save & Exit** | Performs a final verified write to `tasks.json` and exits cleanly |

---

## 🧩 Technical Function Reference

<details>
<summary><b>Click to expand detailed documentation for all functions in <code>todo_app.py</code></b></summary>
<br />

| Function Signature | Responsibility & Return Value |
| :--- | :--- |
| `load_tasks() -> list[dict]` | Checks if `tasks.json` exists; reads and validates that the root JSON payload is a `list`. Gracefully catches `json.JSONDecodeError` and `IOError`, warning the user and returning `[]` on corruption. |
| `save_tasks(tasks) -> bool` | Writes the `tasks` list to `tasks.json` with UTF-8 encoding and 4-space indentation (`indent=4`). Returns `True` on success or `False` if an `IOError` occurs. |
| `get_next_id(tasks) -> int` | Computes `max(task["id"] for task in tasks) + 1` (or `1` when empty), ensuring unique IDs even after arbitrary task deletions. |
| `add_task(tasks) -> None` | Validates non-empty input, maps priority choices (`1–3` with fallback to `"Medium"`), assigns default `"General"` category if blank, stamps `created_at`, appends to `tasks`, and persists. |
| `display_tasks(tasks, filter_status=None) -> None` | Supports optional case-insensitive status filtering (`"Pending"` / `"Completed"`), formats columns cleanly with 36-char ellipsis truncation, and prints `Total`, `Completed`, `Pending`, and `Progress %`. |
| `mark_task_completed(tasks) -> None` | Displays tasks for ID reference, validates integer input, checks if already completed, transitions `status` to `"Completed"`, and saves to disk. |
| `edit_task(tasks) -> None` | Enables partial or full updates to `title`, `priority`, and `category` by Task ID while retaining existing attributes whenever the user presses `Enter`. |
| `delete_task(tasks) -> None` | Locates a task by ID, prompts `Are you sure you want to delete '...'? (y/n):`, removes the item on `'y'`, or safely aborts on any other key. |
| `main() -> None` | Bootstraps state via `load_tasks()` and runs the `while True` interactive CLI event loop until Option `7` is chosen. |

</details>

---

## 💻 Sample CLI Sessions

<details open>
<summary><b>📊 1. Viewing All Tasks &amp; Live Progress Summary</b></summary>

```text
========================================
       DAILY TO-DO LIST MANAGER         
========================================
1. Add a New Task
2. View All Tasks
3. View Pending Tasks Only
4. Mark Task as Completed
5. Edit / Update a Task
6. Delete a Task
7. Save & Exit
----------------------------------------
Select an option (1-7): 2

==============================================================================================
ID    | Status      | Priority | Category     | Task Description                     | Created
----------------------------------------------------------------------------------------------
1     | [Done]      | High     | Study        | Revise Linear Algebra lecture notes  | 2026-10-29 09:30
2     | [Pending]   | High     | Project      | Clean dataset for mini ML project    | 2026-10-29 14:15
3     | [Done]      | High     | Internship   | Complete Auspify Task 2 (To-Do App)  | 2026-10-30 10:00
4     | [Pending]   | Medium   | Study        | Read research paper on Decision T... | 2026-10-30 16:45
==============================================================================================
Summary: Total: 4 | Completed: 2 | Pending: 2 | Progress: 50.0%
```

</details>

<details>
<summary><b>➕ 2. Adding a New Task with Priority &amp; Category</b></summary>

```text
Select an option (1-7): 1

--- Add New Task ---
Enter task description: Build unit tests for JSON storage module
Select Priority: [1] High   [2] Medium   [3] Low (default: Medium)
Priority choice (1-3): 1
Category (e.g., Study, Project, Personal) [Press Enter for General]: Project
Task 'Build unit tests for JSON storage module' added successfully (ID: 5).
```

</details>

<details>
<summary><b>✏️ 3. Editing an Existing Task &amp; Safe Deletion Guard</b></summary>

```text
Select an option (1-7): 5
Enter the Task ID you want to edit: 4

Editing Task: Read research paper on Decision Trees (Press Enter to keep current value)
New description [Read research paper on Decision Trees]: 
New Priority: [1] High  [2] Medium  [3] Low
Priority choice (Current: Medium): 1
New category [Study]: Research
Task updated successfully.

Select an option (1-7): 6
Enter the Task ID to delete: 5
Are you sure you want to delete 'Build unit tests for JSON storage module'? (y/n): y
Task 'Build unit tests for JSON storage module' deleted from the list.
```

</details>

---

## 🛡️ Defensive Error Handling & Edge Cases

| Scenario / Edge Case | Built-In Safeguard |
| :--- | :--- |
| **Missing `tasks.json` on first launch** | Automatically starts with an empty `[]` list and creates `tasks.json` on first save |
| **Corrupted or manually broken JSON** | Catches `json.JSONDecodeError`, alerts user with `[Warning]`, and prevents crash |
| **Blank task description** | Rejects empty/whitespace-only titles with `"Task description cannot be empty!"` |
| **Non-numeric Task ID input (e.g. `abc`)** | Catches `ValueError` cleanly and prompts `"Invalid input! Please enter a numeric Task ID."` |
| **Non-existent Task ID** | Searches safely and informs `"Task with ID X was not found."` |
| **Long task descriptions (`> 36` chars)** | Dynamically slices to 33 chars + `"..."` so table borders never wrap or break alignment |
| **Accidental delete selection** | Requires explicit `'y'` confirmation; any other input cancels deletion safely |

---

## 🗺️ Future Enhancements Roadmap

- [ ] **Due Dates & Overdue Reminders** — Add target deadlines with automatic overdue highlighting
- [ ] **Keyword & Category Search** — Filter tasks by category name, priority level, or search query
- [ ] **Smart Sorting Modes** — Sort view by Priority (`High → Low`), Creation Date, or Status
- [ ] **ANSI Color Terminal Theme** — Optional rich color-coded badges directly inside supported terminals
- [ ] **CSV / Markdown Export** — One-click export of completed and pending task reports

---

## 👤 Author

**Ranithu Dewage**
- GitHub: [@RanithuDewage](https://github.com/RanithuDewage)
- Repository: [To-Do-List-App](https://github.com/RanithuDewage/To-Do-List-App)

---

<div align="center">
  <img src="./assets/footer-wave.svg" alt="Animated Footer Wave" width="100%" />
</div>
