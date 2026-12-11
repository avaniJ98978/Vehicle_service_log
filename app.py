from flask import Flask,render_template,request,jsonify
import sqlite3
from pathlib import Path
from datetime import date
app=Flask(__name__); DB=Path(__file__).with_name("vehicle_service.db")
def db():
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with db() as c:
 c.execute("""CREATE TABLE IF NOT EXISTS services(id INTEGER PRIMARY KEY,vehicle TEXT NOT NULL,service_type TEXT NOT NULL,service_date TEXT NOT NULL,odometer INTEGER DEFAULT 0,cost REAL DEFAULT 0,workshop TEXT DEFAULT '',notes TEXT DEFAULT '',next_date TEXT DEFAULT '',next_odometer INTEGER DEFAULT 0)""")
@app.get("/")
def home(): return render_template("index.html")
@app.get("/api/services")
def all_services():
 with db() as c: rows=c.execute("SELECT * FROM services ORDER BY service_date DESC,id DESC").fetchall()
 return jsonify([dict(r) for r in rows])
@app.post("/api/services")
def add():
 d=request.get_json() or {}
 if not all(str(d.get(k,"")).strip() for k in ("vehicle","service_type","service_date")): return jsonify(error="Vehicle, service type and service date are required."),400
 try:
  from datetime import datetime
  datetime.strptime(d["service_date"],"%Y-%m-%d")
  if d.get("next_date"): datetime.strptime(d["next_date"],"%Y-%m-%d")
  vals=(d["vehicle"].strip(),d["service_type"],d["service_date"],max(0,int(d.get("odometer") or 0)),max(0,float(d.get("cost") or 0)),d.get("workshop","").strip(),d.get("notes","").strip(),d.get("next_date",""),max(0,int(d.get("next_odometer") or 0)))
 except (ValueError,TypeError): return jsonify(error="Check the dates, mileage and cost fields."),400
 with db() as c:
  cur=c.execute("INSERT INTO services(vehicle,service_type,service_date,odometer,cost,workshop,notes,next_date,next_odometer) VALUES(?,?,?,?,?,?,?,?,?)",vals)
  row=c.execute("SELECT * FROM services WHERE id=?",(cur.lastrowid,)).fetchone()
 return jsonify(dict(row)),201
@app.delete("/api/services/<int:i>")
def delete(i):
 with db() as c: cur=c.execute("DELETE FROM services WHERE id=?",(i,))
 return (jsonify(deleted=True) if cur.rowcount else (jsonify(error="Not found"),404))
if __name__=="__main__": app.run(debug=True)
