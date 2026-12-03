from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, TelemetryLog
from pydantic import BaseModel

app = FastAPI(title="Robotic Arm Telemetry")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class TelemetryInput(BaseModel):
    servo_base: int
    servo_shoulder: int
    servo_elbow: int
    servo_gripper: int
    temperature: float

@app.get("/")
def health_check():
    return {"status": "API is running"}

@app.post("/telemetry/")
def log_telemetry(data: TelemetryInput, db: Session = Depends(get_db)):
    new_log = TelemetryLog(
        servo_base=data.servo_base,
        servo_shoulder=data.servo_shoulder,
        servo_elbow=data.servo_elbow,
        servo_gripper=data.servo_gripper,
        temperature=data.temperature
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return {"status": "saved", "id": new_log.id}

@app.get("/telemetry/latest")
def get_latest(db: Session = Depends(get_db)):
    latest = db.query(TelemetryLog).order_by(TelemetryLog.id.desc()).first()
    if not latest:
        raise HTTPException(status_code=404, detail="No telemetry data found yet.")
    return latest
