# Campus Events

Odoo 20 campus club event registration system for classroom assignments and demonstrations.

## Features

- **Club management**: club name, description, event list
- **Event management**: event name, club, tags, start/end time, location, capacity, state
- **Registration management**: student registration, confirmation, waitlisting, check-in, cancellation
- **Capacity control**: registrations automatically move to the waitlist when capacity is reached; canceling a registration automatically promotes the next waitlisted student
- **Computed fields**: registered count, remaining seats, full status, attendance rate
- **State flow**: Draft → Registration Open → Registration Closed → Done; cancellation supported
- **Security**: internal users are read-only; Event Manager can create, edit, and delete; administrators are added to the group automatically on installation

## Data Models

| Model | Description |
|---|---|
| `campus.event` | Event |
| `campus.event.registration` | Registration |
| `campus.club` | Club |
| `campus.event.tag` | Event tag |

## Installation

1. Place the `campus_event` directory in Odoo's `addons_path`
2. Restart the Odoo service
3. In developer mode, update the apps list, search for **Campus Events**, and install it
4. Installing the demo data creates 6 clubs, 7 tags, 7 events, and 12 registrations

## Demo Walkthrough

1. Open **Campus Events → Events**
2. View **Board Game Night**: capacity is 2, with 2 confirmed and 1 waitlisted, so it shows as full
3. In the Registrations tab, cancel one confirmed student
   - The waitlisted student is automatically promoted to Confirmed
4. Open **Python for Beginners Workshop** (Draft) and click **Open Registration**
5. Add a registration and click **Confirm**
6. After the registration is confirmed, click **Check In**; the state becomes Attended
7. After the event ends, click **Mark as Done**
8. Switch to the **Kanban** or **Calendar** view to see the event distribution

## Menu Structure

```
Campus Events
├── Events
├── Registrations
└── Configuration
    ├── Clubs
    └── Tags
```

## Notes

- Module authors should change `author` in `__manifest__.py` to their own name
- Demo data uses the `noupdate` mechanism, so existing modified records are not overwritten during upgrades
