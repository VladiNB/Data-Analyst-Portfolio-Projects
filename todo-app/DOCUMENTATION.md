# To-Do List Application - Developer Documentation

## Table of Contents

1. [Architecture](#architecture)
2. [API Reference](#api-reference)
3. [Code Examples](#code-examples)
4. [Local Storage Details](#local-storage-details)
5. [Extending the App](#extending-the-app)
6. [Debugging](#debugging)

## Architecture

### Class Structure

The application uses a single `TodoApp` class that encapsulates all functionality:

```
TodoApp
├── State Management
│   ├── todos[] - Array of todo objects
│   ├── currentFilter - Active filter state
│   └── currentEditId - Current edit mode
├── DOM References
│   ├── todoInput - Input field
│   ├── todoList - Todo container
│   ├── filterBtns - Filter buttons
│   └── ...
├── Methods
│   ├── CRUD Operations
│   ├── State Management
│   ├── Rendering
│   └── Storage
└── Event Handlers
    └── User interactions
```

### Data Flow

```
User Input
    ↓
Event Handler
    ↓
State Update
    ↓
Save to LocalStorage
    ↓
Render to DOM
```

## API Reference

### Constructor

```javascript
const app = new TodoApp()
```

Initializes the application, loads data from storage, and sets up event listeners.

### Public Methods

#### `addTodo()`
Adds a new todo from the input field.

```javascript
app.addTodo()
```

**Parameters**: None (reads from `todoInput.value`)

**Returns**: Undefined

**Side Effects**: 
- Clears input field
- Saves to localStorage
- Triggers render

#### `toggleTodo(id)`
Marks a todo as complete or incomplete.

```javascript
app.toggleTodo(123456789)
```

**Parameters**:
- `id` (Number) - Todo ID

**Returns**: Undefined

**Side Effects**:
- Updates todo completion status
- Saves to localStorage
- Triggers render

#### `deleteTodo(id)`
Removes a todo from the list.

```javascript
app.deleteTodo(123456789)
```

**Parameters**:
- `id` (Number) - Todo ID

**Returns**: Undefined

**Side Effects**:
- Removes todo from array
- Saves to localStorage
- Triggers render

#### `editTodo(id)`
Edits a todo's text via prompt dialog.

```javascript
app.editTodo(123456789)
```

**Parameters**:
- `id` (Number) - Todo ID

**Returns**: Undefined

**Side Effects**:
- Shows prompt dialog
- Updates todo text if confirmed
- Saves to localStorage
- Triggers render

#### `setFilter(btn)`
Changes the active filter.

```javascript
app.setFilter(document.querySelector('[data-filter="active"]'))
```

**Parameters**:
- `btn` (HTMLElement) - Filter button element

**Returns**: Undefined

**Side Effects**:
- Updates currentFilter
- Updates button styling
- Triggers render

#### `clearCompleted()`
Removes all completed todos.

```javascript
app.clearCompleted()
```

**Parameters**: None

**Returns**: Undefined

**Side Effects**:
- Filters out completed todos
- Saves to localStorage
- Triggers render

#### `clearAll()`
Removes all todos.

```javascript
app.clearAll()
```

**Parameters**: None

**Returns**: Undefined

**Side Effects**:
- Clears todos array
- Saves to localStorage
- Triggers render

#### `render()`
Renders todos to the DOM based on current filter.

```javascript
app.render()
```

**Parameters**: None

**Returns**: Undefined

**Side Effects**:
- Updates DOM
- Updates statistics
- Shows/hides empty state

#### `saveToLocalStorage()`
Persists todos to browser storage.

```javascript
app.saveToLocalStorage()
```

**Parameters**: None

**Returns**: Undefined

#### `loadFromLocalStorage()`
Retrieves todos from browser storage.

```javascript
app.loadFromLocalStorage()
```

**Parameters**: None

**Returns**: Undefined

### Private Methods

#### `getFilteredTodos()`
Returns todos based on current filter.

```javascript
const filtered = app.getFilteredTodos() // Internal use
```

#### `updateStats()`
Updates statistics display.

#### `showConfirmation(message, callback)`
Shows confirmation dialog.

#### `hideConfirmation()`
Hides confirmation dialog.

#### `escapeHtml(text)`
Prevents XSS by escaping HTML characters.

## Code Examples

### Example 1: Creating and Managing Todos Programmatically

```javascript
// Initialize app
const app = new TodoApp();

// Add todos directly
app.todos.push({
    id: Date.now(),
    text: 'Buy groceries',
    completed: false,
    date: new Date().toLocaleDateString()
});

// Save changes
app.saveToLocalStorage();
app.render();
```

### Example 2: Working with Filters

```javascript
// Get active todos
const activeTodos = app.todos.filter(t => !t.completed);

// Get completed todos
const completedTodos = app.todos.filter(t => t.completed);

// Change filter programmatically
const activeBtn = document.querySelector('[data-filter="active"]');
app.setFilter(activeBtn);
```

### Example 3: Exporting Todo Data

```javascript
// Export as JSON
const json = JSON.stringify(app.todos, null, 2);
console.log(json);

// Export as CSV
const csv = app.todos
    .map(t => `"${t.text}",${t.completed},${t.date}`)
    .join('\n');
console.log(csv);
```

### Example 4: Batch Operations

```javascript
// Mark all as complete
app.todos.forEach(t => t.completed = true);
app.saveToLocalStorage();
app.render();

// Delete all tasks with specific text
app.todos = app.todos.filter(t => !t.text.includes('SPAM'));
app.saveToLocalStorage();
app.render();
```

## Local Storage Details

### Storage Format

Todos are stored as a JSON string:

```json
[
    {
        "id": 1708000000000,
        "text": "Buy milk",
        "completed": false,
        "date": "Feb 15, 2:30 PM"
    },
    {
        "id": 1708000100000,
        "text": "Write report",
        "completed": true,
        "date": "Feb 14, 10:15 AM"
    }
]
```

### Storage Limitations

- **Capacity**: ~5-10MB per domain (browser dependent)
- **Data Type**: String only (JSON serialized)
- **Scope**: Per-domain (separate for each website)
- **Persistence**: Until manually cleared or cache cleared

### Storage Quota Detection

```javascript
function checkStorageQuota() {
    if (navigator.storage) {
        navigator.storage.estimate().then(estimate => {
            console.log(`Used: ${estimate.usage} bytes`);
            console.log(`Quota: ${estimate.quota} bytes`);
        });
    }
}
```

### Handling Storage Errors

```javascript
try {
    localStorage.setItem('todos', JSON.stringify(app.todos));
} catch (e) {
    if (e.name === 'QuotaExceededError') {
        console.error('Storage quota exceeded');
    } else if (e.name === 'SecurityError') {
        console.error('Storage access denied (private mode?)');
    }
}
```

## Extending the App

### Adding Priority Levels

```javascript
// Modify todo object
const todo = {
    id: Date.now(),
    text: 'Task',
    completed: false,
    date: new Date().toLocaleDateString(),
    priority: 'high' // New field
};

// Add method to class
setPriority(id, priority) {
    const todo = this.todos.find(t => t.id === id);
    if (todo) {
        todo.priority = priority;
        this.saveToLocalStorage();
        this.render();
    }
}
```

### Adding Due Dates

```javascript
// Add to class
addTodoWithDueDate(text, dueDate) {
    const todo = {
        id: Date.now(),
        text: text,
        completed: false,
        date: new Date().toLocaleDateString(),
        dueDate: dueDate
    };
    this.todos.unshift(todo);
    this.saveToLocalStorage();
    this.render();
}
```

### Adding Categories

```javascript
// Filter by category
getTodosByCategory(category) {
    return this.todos.filter(t => t.category === category);
}

// Get unique categories
getCategories() {
    return [...new Set(this.todos.map(t => t.category))].filter(Boolean);
}
```

### Adding Search

```javascript
searchTodos(query) {
    return this.todos.filter(t => 
        t.text.toLowerCase().includes(query.toLowerCase())
    );
}
```

## Debugging

### Logging Todos

```javascript
// In browser console
JSON.parse(localStorage.getItem('todos'))

// Pretty print
console.table(JSON.parse(localStorage.getItem('todos')))
```

### Inspecting State

```javascript
// Add to script.js for debugging
window.app = new TodoApp();

// In console
app.todos
app.currentFilter
app.getFilteredTodos()
```

### Clearing Data

```javascript
// Clear all storage
localStorage.clear();

// Clear only todos
localStorage.removeItem('todos');

// Reload page
location.reload();
```

### Common Issues

**Issue**: Tasks not persisting
```javascript
// Check if localStorage is available
console.log(typeof(Storage) !== 'undefined');

// Check browser mode
console.log(navigator.onLine);
```

**Issue**: Duplicate IDs
```javascript
// Verify ID uniqueness
const ids = app.todos.map(t => t.id);
const unique = new Set(ids);
console.log(ids.length === unique.size);
```

**Issue**: JSON parsing errors
```javascript
// Test JSON parsing
try {
    const todos = JSON.parse(localStorage.getItem('todos'));
    console.log(todos);
} catch (e) {
    console.error('Parse error:', e);
    localStorage.clear();
}
```

---

**Version**: 1.0.0  
**Last Updated**: June 2026
