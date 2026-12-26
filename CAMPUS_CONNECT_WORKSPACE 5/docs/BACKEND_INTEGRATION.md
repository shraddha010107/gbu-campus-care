# Backend integration checklist

The current project is a browser-only interactive prototype. Before a university-wide launch, implement the following on a secure server.

## Core data entities
- Users, roles and department memberships.
- Campus areas, hostels, blocks, floors, rooms and public/school locations.
- Complaints and their original submitter records.
- Complaint merge relationships (master complaint and linked duplicate reports).
- Review decisions, forwarding batches and rejection reasons.
- Department assignments and named JE responsibility.
- Vendor/technician coordination records (entered by JE; no vendor/technician login).
- Work schedules, deadlines, timer start events and deadline revisions.
- Progress updates, completion notes/evidence and complainant confirmations.
- Notifications and append-only activity history.

## Server-enforced permissions
- Students can create complaints only in the hostel category assigned to their profile and can see only their own reports (plus the master progress for a merged report).
- Faculty can create and see their own School Area and Public Area reports.
- Chief Warden can review hostel complaints, merge duplicates, and forward reviewed hostel complaints.
- Director of Works can see all campus areas, merge, edit, reject, approve, assign departments/JEs and monitor all timers.
- Each JE can act only on work orders assigned to that JE/department. JEs record coordination, schedule, start timers, update progress and submit completion.
- Administrator can manage identities, roles, departments and location/category configuration. Administrative permissions must not silently grant complaint approval authority.

## Workflow events
Every meaningful action should be a server transaction that updates the complaint and writes an immutable activity event. Notify only the relevant people. A JE timer starts only on an explicit JE action after scheduling and coordination. Deadline revisions must preserve the previous deadline and the reason for change.

## Production requirements
- University authentication or secure identity provider.
- Shared database and API.
- Server-side role/area/department checks.
- File storage for completion evidence.
- Notification delivery (in-app plus configured email/SMS/push channels).
- Audit logging, backups, monitoring and deployment configuration.
- Validate the actual GBU department hierarchy, complaint routes and location lists with the university before release.
