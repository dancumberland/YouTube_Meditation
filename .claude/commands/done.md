# Done

Mark a task or client session as complete.

## Arguments

- `$ARGUMENTS` - Task name, client name, or description of what's done

## What This Does

Determines what the user is marking as done:

1. **If it's a task**: Mark the task complete in pm.db
2. **If it's a client session**: Log the session and sync to PROJECT.md

## Instructions

Parse `$ARGUMENTS` to determine what's being completed.

### For Tasks:

```python
import sys
PM_HOME = '/Users/dancumberland/Documents/Work/Project_Management'
sys.path.insert(0, f'{PM_HOME}/lib')
from tasks import list_tasks, complete_task

# Search for matching task
tasks = list_tasks()
# Find task matching the description
# complete_task(task_id)
```

### For Client Sessions:

```python
import sys
PM_HOME = '/Users/dancumberland/Documents/Work/Project_Management'
sys.path.insert(0, f'{PM_HOME}/lib')
from project_sync import end_session

result = end_session(
    client="CLIENT_NAME",
    summary="WHAT_WAS_DONE",
    next_steps=None  # Ask if relevant
)
```

After completion:
1. Confirm what was marked done
2. Show the next recommended task from focus list
3. Update the user on their progress

If unclear what's being completed, ask the user to clarify.
