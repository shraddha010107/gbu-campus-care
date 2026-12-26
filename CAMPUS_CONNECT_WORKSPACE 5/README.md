# GBU CARE — Interactive Campus Complaint & Maintenance Demo

A React + TypeScript + Vite frontend prototype for the Gautam Buddha University campus complaint and maintenance workflow. The interface is designed around clear actions, readable statuses and different workspaces for each role.

## Run locally

Requirements: Node.js and npm.

```bash
npm install
npm run dev
```

Open the local URL printed by Vite (normally http://localhost:5173).

To check a production build:

```bash
npm run build
```

## Demo sign-in

All demo accounts use password `gbu123`.

| Role | Demo email |
|---|---|
| Boys' hostel student | student@gbu.ac.in |
| Girls' hostel student | girlstudent@gbu.ac.in |
| Faculty | faculty@gbu.ac.in |
| Chief Warden | warden@gbu.ac.in |
| Director of Works | director@gbu.ac.in |
| JE – Civil | je.civil@gbu.ac.in |
| JE – Electrical | je.electrical@gbu.ac.in |
| JE – Horticulture | je.horti@gbu.ac.in |
| JE – Water/Sanitation | je.water@gbu.ac.in |
| Administrator | admin@gbu.ac.in |

The login page has a demo-account picker. The GBU CARE logo returns to the public homepage.

## What is interactive in this demo

### Student and faculty
- Submit a complaint and see it in My Complaints.
- Students are restricted to their demo profile's Boys' or Girls' Hostel area.
- Faculty can submit for School Area or Public Area.
- Open a complaint to see its workflow timeline, activity history and JE-entered deadline countdown.
- Confirm a completed complaint or report that it is still unresolved.

### Chief Warden
- View hostel complaints in a dedicated review desk.
- Edit complaint details and mark a complaint reviewed.
- Select duplicate complaints and merge them into a master complaint while retaining original records.
- Forward reviewed complaints individually or in a selected batch to the Director of Works.
- See forwarding history.

### Director of Works
- View complaints from hostel, school and public areas in one Complaint Management page.
- Edit, merge, reject (with a reason), approve and assign complaints to a department and a named JE.
- See department workload, assigned JEs, deadlines and overdue work.
- View performance summaries.

### Department-specific JEs
- Separate accounts and work queues for Civil, Electrical, Horticulture and Water/Sanitation.
- Record vendor and technician names after coordinating with them outside the application. Vendors and technicians have no accounts or dashboards.
- Select a scheduled date/time and expected completion deadline using date-time controls.
- Explicitly start the timer after coordination.
- Update progress and record completion after receiving and verifying the technician's update.
- See assigned work in a calendar view.

### Administrator
- View system-level information and a demo user directory.
- Add a user entry to the current demo directory screen.

## Important limitations

This is an interactive frontend demonstration, not a production multi-user application:
- Demo authentication and role visibility run in the browser and are not secure access controls.
- Complaints and notifications are stored in browser localStorage. They are not shared across different accounts, browsers or devices.
- Notifications are in-app demo notices; email, SMS and push delivery are not connected.
- The admin user-directory screen is a demonstration and is not connected to a real identity provider.
- The current location field is a text field; final hostel/block/room and university location lists must be supplied and configured.
- Actual university approval routing and department names should be confirmed by GBU before deployment.

Before production, connect a secure backend and shared database, enforce permissions server-side, integrate university authentication, persist user/department configuration, and connect notification delivery. The frontend demo must not be treated as a secure production system.
