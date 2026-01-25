# Project Sync

Sync all PROJECT.md files with the central PM database.

## What This Does

1. Reads all `projects/*.md` files
2. Extracts frontmatter (client, last_contact, next_action, status)
3. Updates the `client_signals` table in pm.db
4. Reports any stale clients (no contact in 14+ days)

## Instructions

Run the project sync and report results:

```python
import sys
PM_HOME = '/Users/dancumberland/Documents/Work/Project_Management'
sys.path.insert(0, f'{PM_HOME}/lib')
from project_sync import sync_projects, get_stale_clients, list_projects

# Sync all projects
result = sync_projects()
print(f"Synced {result['synced_count']} projects")

# Check for stale clients
stale = get_stale_clients(days=14)
if stale:
    print(f"\n⚠️ {len(stale)} clients need attention:")
    for c in stale:
        print(f"  - {c['client']}: last contact {c['last_contact'] or 'never'}")

# List all projects
print("\nAll projects:")
for p in list_projects():
    status_icon = "🟢" if p['status'] == 'active' else "⚪"
    print(f"  {status_icon} {p['client']}")
    if p['last_contact']:
        print(f"     Last: {p['last_contact']}")
    if p['next_action']:
        print(f"     Next: {p['next_action']}")
```

Report the sync results to the user in a clean format.
