# To-Do List Application - Interactive Tutorial

## Getting Started

### Step 1: Open the Application
1. Open `index.html` in your web browser
2. You should see a clean interface with a purple header
3. The app is ready to use!

### Step 2: Add Your First Task
1. Click in the input field (where it says "Add a new task...")
2. Type: "Learn about local storage"
3. Press Enter or click the "Add" button
4. You'll see your task appear in the list!

### Step 3: Complete a Task
1. Click the checkbox next to your task
2. Notice the task text becomes grayed out and struck through
3. Check the statistics - "Completed" count increases

### Step 4: Add More Tasks
Let's add several tasks to practice:

```
1. Read a book
2. Exercise for 30 minutes
3. Complete project
4. Call a friend
5. Make dinner
```

Add each one by typing and pressing Enter.

## Using Filters

### Filter by Status

**Active Filter**:
1. Click the "Active" button
2. Only incomplete tasks appear
3. Great for focusing on what needs to be done

**Completed Filter**:
1. Click the "Completed" button
2. Only finished tasks appear
3. Useful for reviewing accomplishments

**All Filter**:
1. Click the "All" button
2. See all tasks regardless of status

## Managing Tasks

### Edit a Task
1. Hover over a task
2. Click the pencil (edit) icon
3. A dialog will appear with the current text
4. Change the text as needed
5. Click OK to save

### Delete a Task
1. Click the trash icon on a task
2. The task is immediately removed
3. If you make a mistake, refresh the page (undo)

### Delete Multiple Tasks

**Clear Completed**:
1. Click "Clear Completed" button
2. All finished tasks are removed
3. Active tasks remain

**Clear All**:
1. Click "Clear All" button
2. A confirmation dialog appears
3. Click "Yes, Delete" to confirm
4. All tasks are removed

## Understanding Local Storage

### What is Local Storage?

Local Storage is a browser feature that saves data on your computer:
- **Automatic**: No need to manually save
- **Persistent**: Data survives browser restarts
- **Per-Domain**: Each website has separate storage
- **Secure**: Websites can't access other sites' data

### Viewing Your Stored Data

1. Open browser Developer Tools (F12 or Right-click → Inspect)
2. Go to "Application" or "Storage" tab
3. Click "Local Storage" on the left
4. Click your website URL
5. You'll see a table with:
   - Key: `todos`
   - Value: Your tasks in JSON format

### Example Storage Data

```json
[
  {
    "id": 1708016400000,
    "text": "Learn about local storage",
    "completed": true,
    "date": "Feb 15, 3:00 PM"
  },
  {
    "id": 1708016500000,
    "text": "Read a book",
    "completed": false,
    "date": "Feb 15, 3:01 PM"
  }
]
```

## Practical Exercises

### Exercise 1: Daily Tasks
1. Clear all tasks (or open in private mode)
2. Add your actual tasks for today:
   - "Morning workout"
   - "Check emails"
   - "Team meeting at 2 PM"
   - "Grocery shopping"
   - "Review code"
3. Complete tasks as you do them
4. Refresh the page - your tasks persist!

### Exercise 2: Project Planning
1. Create a list for your next project:
   - "Design mockups"
   - "Set up development environment"
   - "Create database schema"
   - "Develop API"
   - "Build frontend"
   - "Test features"
   - "Deploy"
2. Sort by completing items in order
3. Notice how progress is tracked in statistics

### Exercise 3: Shopping List
1. Create a shopping list:
   - "Milk"
   - "Eggs"
   - "Bread"
   - "Vegetables"
   - "Coffee"
2. As you shop, check items off
3. Clear completed when done

## Advanced Tips

### Keyboard Shortcuts
- **Enter** - Add task (when input focused)
- **Click checkbox** - Mark complete/incomplete
- **Click edit** - Modify task text
- **Click delete** - Remove task

### Browser DevTools Console Commands

Open Console (F12 → Console tab):

```javascript
// View all todos
JSON.parse(localStorage.getItem('todos'))

// View formatted
console.table(JSON.parse(localStorage.getItem('todos')))

// Count tasks
JSON.parse(localStorage.getItem('todos')).length

// Export as text
JSON.parse(localStorage.getItem('todos'))
  .map(t => (t.completed ? '[✓]' : '[ ]') + ' ' + t.text)
  .join('\n')

// Clear data (if needed)
localStorage.removeItem('todos')
```

### Data Management

**Backup your tasks**:
1. Open Console
2. Copy the output of: `JSON.stringify(JSON.parse(localStorage.getItem('todos')), null, 2)`
3. Paste into a text file
4. Save it for backup

**Restore from backup**:
1. Open Console
2. Paste: `localStorage.setItem('todos', '[paste your backup data]')`
3. Refresh page

## Understanding the Statistics Panel

**Total**: Sum of all tasks (completed + active)

**Active**: Tasks that need to be done

**Completed**: Tasks you've finished

**Example**:
- Add 5 tasks → Total: 5, Active: 5, Completed: 0
- Complete 2 tasks → Total: 5, Active: 3, Completed: 2
- Delete 1 completed → Total: 4, Active: 3, Completed: 1

## Troubleshooting

### "My tasks disappeared!"

**Possible Causes**:
1. Cleared browser cache
2. Using Private/Incognito mode (data not saved)
3. Cleared Local Storage manually

**Solution**: Add tasks again, they'll now be saved properly

### "Tasks not saving"

**Check**:
1. Is localStorage enabled? (Settings → Privacy → Cookies)
2. Are you in private/incognito mode?
3. Check browser console for errors (F12 → Console)

### "Can't see all tasks"

**Check**:
1. Is the correct filter selected? (Should be "All")
2. Try scrolling in the task area
3. Open DevTools to check if data exists in storage

## Features Review Checklist

- [ ] Can add tasks
- [ ] Can mark tasks complete
- [ ] Can edit tasks
- [ ] Can delete tasks
- [ ] Can filter by status
- [ ] Statistics update correctly
- [ ] Tasks persist after refresh
- [ ] Can clear completed tasks
- [ ] Can clear all tasks
- [ ] UI is responsive on mobile
- [ ] Confirmation dialogs work
- [ ] No console errors

## Next Steps

### Learn More About Local Storage
- MDN Web Docs: Web Storage API
- W3C Specification
- Browser DevTools Tutorial

### Modify the App
Try these enhancements:
1. Add due dates to tasks
2. Add priority levels (High/Medium/Low)
3. Add categories or tags
4. Add task search feature
5. Add dark mode toggle

### Build Similar Projects
- Note-taking app
- Budget tracker
- Habit tracker
- Reading list manager

## Quick Reference

| Action | How To |
|--------|-------|
| Add task | Type + Enter or Click Add |
| Complete task | Click checkbox |
| Edit task | Click pencil icon |
| Delete task | Click trash icon |
| Filter by status | Click filter button |
| Clear completed | Click "Clear Completed" button |
| Clear all tasks | Click "Clear All" button |
| View storage data | DevTools → Application → Local Storage |
| Export data | `JSON.stringify(JSON.parse(localStorage.getItem('todos')), null, 2)` |

---

**Happy organizing!** 🎯

**Version**: 1.0.0  
**Last Updated**: June 2026
