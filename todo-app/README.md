# To-Do List Application

A feature-rich, responsive to-do list application with local storage functionality. Built with vanilla HTML, CSS, and JavaScript.

## Features

✅ **Add Tasks** - Quickly add new tasks to your list
✅ **Mark Complete** - Check off tasks as you complete them
✅ **Edit Tasks** - Update task descriptions at any time
✅ **Delete Tasks** - Remove individual tasks
✅ **Filter Tasks** - View all, active, or completed tasks
✅ **Statistics** - Real-time count of total, active, and completed tasks
✅ **Local Storage** - All tasks are automatically saved to browser storage
✅ **Timestamps** - Each task shows when it was created
✅ **Responsive Design** - Works seamlessly on desktop and mobile
✅ **Confirmation Dialogs** - Prevent accidental deletion with confirmation prompts

## How to Use

### Getting Started

1. Open `index.html` in your web browser
2. Start adding tasks in the input field
3. Press Enter or click the Add button

### Managing Tasks

- **Add Task**: Type in the input field and press Enter or click "Add"
- **Complete Task**: Click the checkbox next to a task
- **Edit Task**: Click the edit icon (pencil) to modify the task text
- **Delete Task**: Click the trash icon to remove the task
- **Filter Tasks**: Use the filter buttons to view all, active, or completed tasks

### Clearing Tasks

- **Clear Completed**: Removes all finished tasks
- **Clear All**: Removes all tasks (use with caution!)

## Technical Details

### Architecture

- **TodoApp Class**: Main application controller
- **Local Storage API**: For persistent data storage
- **Event Delegation**: Efficient event handling
- **DOM Manipulation**: Dynamic rendering of todo items

### Key Functions

```javascript
// Core Methods
addTodo()           // Add new task
toggleTodo(id)      // Mark task complete/incomplete
deleteTodo(id)      // Remove task
editTodo(id)        // Update task text
setFilter(btn)      // Change view filter
clearCompleted()    // Remove all completed tasks
clearAll()          // Remove all tasks
render()            // Render tasks to DOM
saveToLocalStorage() // Persist data
loadFromLocalStorage() // Retrieve saved data
```

### Data Structure

Each todo object contains:

```javascript
{
    id: 1234567890,      // Unique timestamp-based ID
    text: "Task name",   // Task description
    completed: false,    // Completion status
    date: "Jan 15, 2:30 PM" // Creation timestamp
}
```

## Local Storage

### How It Works

- Todos are automatically saved to `localStorage` whenever changes are made
- Data is retrieved from `localStorage` when the page loads
- Data persists across browser sessions until manually cleared

### Storage Key

- **Key**: `todos`
- **Format**: JSON array of todo objects
- **Size**: Typically < 50KB for most users

### Viewing Stored Data

In browser console:
```javascript
JSON.parse(localStorage.getItem('todos'))
```

### Clearing Local Storage

To clear all saved todos:
```javascript
localStorage.removeItem('todos');
```

## Browser Compatibility

- Chrome 4+
- Firefox 3.5+
- Safari 4+
- Edge (all versions)
- Opera 10.5+
- IE 8+

## File Structure

```
todo-app/
├── index.html      # Main HTML file
├── styles.css      # CSS styling
├── script.js       # JavaScript logic
└── README.md       # This file
```

## Keyboard Shortcuts

- **Enter** - Add a new task (when input is focused)
- **Esc** - Close confirmation modal (future enhancement)

## UI/UX Features

### Visual Design
- Modern gradient header
- Smooth animations and transitions
- Color-coded action buttons
- Clear visual feedback for interactions
- Professional typography

### User Experience
- Intuitive interface
- Responsive layout for all screen sizes
- Loading from local storage on page load
- Real-time statistics updates
- Confirmation dialogs for destructive actions
- Focus management for accessibility

### Accessibility
- Semantic HTML
- ARIA labels (future enhancement)
- Keyboard navigation support
- Clear visual indicators
- Font Awesome icons with fallback text

## Features Explained

### Filter System
- **All**: Shows every task regardless of status
- **Active**: Shows only incomplete tasks
- **Completed**: Shows only finished tasks

### Statistics Panel
- **Total**: Count of all tasks
- **Active**: Count of incomplete tasks
- **Completed**: Count of finished tasks

### Confirmation System
- Prevents accidental deletion of multiple tasks
- Modal dialog with clear messaging
- Click outside modal to cancel

## Future Enhancements

- [ ] Task categories/tags
- [ ] Due dates and reminders
- [ ] Priority levels
- [ ] Task descriptions
- [ ] Dark mode toggle
- [ ] Import/Export functionality
- [ ] Recurring tasks
- [ ] Drag-and-drop reordering
- [ ] Task search
- [ ] Cloud sync capability

## Performance

- Efficient DOM updates
- Optimized event handling
- Local storage compression
- No external API calls
- Fast render times

## Security

- XSS prevention through HTML escaping
- No sensitive data collection
- Client-side storage only
- No external dependencies

## Troubleshooting

### Tasks Not Saving?
1. Check if localStorage is enabled in browser settings
2. Verify browser is not in private/incognito mode
3. Check browser console for errors

### Tasks Not Loading?
1. Clear browser cache
2. Reset localStorage: `localStorage.clear()`
3. Refresh the page

### Performance Issues?
1. Clear completed tasks regularly
2. Check browser console for JavaScript errors
3. Clear localStorage if it exceeds 5MB

## Development

### Code Style
- ES6+ JavaScript
- Modular class-based architecture
- BEM CSS naming convention
- Clean, readable code

### Testing
To test:
1. Add multiple tasks
2. Toggle completion status
3. Edit task text
4. Filter by status
5. Clear completed/all
6. Refresh page and verify persistence

## License

Open source - Feel free to use and modify

## Support

For issues or suggestions, please refer to the GitHub repository.

---

**Last Updated**: June 2026  
**Version**: 1.0.0  
**Author**: Vladi NB
