# GBU CARE — Functional Design Notes

## Design principle
Use a lively, clear, task-oriented campus service interface. Prioritise recognition, readable status labels, obvious next actions and role-specific workspaces over decorative premium styling or dense dashboard cards.

## Roles and workspaces
- Student: report hostel issues, track each stage and deadline, confirm resolution or reopen.
- Faculty: report School Area and Public Area issues and track progress.
- Chief Warden: review hostel complaints, edit details, merge duplicates, mark reviewed, and forward reviewed complaints individually or in batches.
- Director of Works: see all complaints across hostels, school areas and public areas; edit, merge, reject with reason, approve, assign department and named JE, monitor timers and overdue work.
- JE – Civil, JE – Electrical, JE – Horticulture, JE – Water/Sanitation: independent accounts and queues. Each JE records external vendor/technician coordination, schedules work, sets a deadline, manually starts the timer, updates progress and marks work complete after verification.
- Administrator: manage users, roles, departments, campus locations and system configuration. The current UI only demonstrates part of this administration experience.

Vendors and technicians do not have application accounts. The JE communicates with them outside GBU CARE and records the agreed details and updates.

## Main workflow
1. Student submits within their registered hostel category; faculty submits for School Area or Public Area.
2. Chief Warden reviews hostel complaints, edits details where needed, merges duplicates while preserving original records, and forwards reviewed complaints to the Director in batches or individually.
3. Director has university-wide visibility and can review, edit, merge, reject with reason, approve, assign a department and named JE, and monitor deadlines.
4. JE contacts vendor/technician outside the app, records names and agreed work details, selects schedule and expected completion using date/time controls, then manually starts the timer.
5. JE monitors work, records progress and delays, revises deadlines with a history entry, and marks work complete after receiving and verifying the technician update.
6. Student/faculty sees the workflow and deadline countdown, then confirms resolution or reopens the complaint.
7. Notifications and complaint history record important changes.

## Demo implementation notes
- React + TypeScript + Vite.
- Browser localStorage for demonstration data only.
- Role-specific navigation and frontend action gating.
- No production backend, real authentication, server-side permissions, email/SMS/push or shared multi-device data yet.
- Department list and location hierarchy must be validated with GBU.
