# AutoLedger — Vehicle Service Log

A responsive vehicle maintenance tracker built with HTML, CSS, JavaScript, Flask and SQLite.

## Features
- Add service records: vehicle/registration, service type, date, odometer, cost, workshop and notes.
- Set next expected service date and next odometer target.
- View chronological service timeline and filter by vehicle.
- Due/upcoming list automatically compares next service dates with today's date.
- Dashboard totals for records, maintenance spend, due and upcoming services.
- SQLite persistence: data remains after closing/restarting the app.

## Requirements
- Python 3.9+
- No external dataset or API required.

## Windows setup
Open PowerShell in the extracted project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
Open http://127.0.0.1:5000.

## macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## First use
1. Choose **Log a service**.
2. Enter vehicle name/registration, service type and service date.
3. Add mileage, cost, workshop and notes as available.
4. Set the next expected service date and/or odometer target.
5. Save. The record appears in the timeline; the next date appears in Due & upcoming.

## Files
```text
vehicle_service_log/
├── app.py
├── requirements.txt
├── README.md
├── vehicle_service.db  # created automatically
├── templates/index.html
└── static/
    ├── style.css
    └── app.js
```

## Notes
- Date-based due status uses the computer/server's current date.
- Odometer targets are recorded and shown as reminders; this version does not receive live vehicle mileage or automatically detect a mileage threshold.
- This is a local single-user app. For public deployment, add authentication, backups and production database/security settings.
