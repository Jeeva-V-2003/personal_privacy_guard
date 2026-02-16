from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import logging

from ..storage import VectorDatabase
from ..config import settings

logger = logging.getLogger(__name__)

app = FastAPI(title="Sentinel Shield API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = VectorDatabase(settings.lancedb_path)

class Alert(BaseModel):
    timestamp: datetime
    src_ip: str
    dst_ip: str
    dst_port: int
    domain: Optional[str]
    risk_level: str
    ai_analysis: str

@app.get("/")
def root():
    return {"message": "Sentinel Shield API", "status": "active"}

@app.get("/alerts/recent", response_model=List[dict])
def get_recent_alerts(limit: int = 50):
    """Get recent security alerts"""
    try:
        alerts = db.get_recent_alerts(limit=limit)
        return alerts
    except Exception as e:
        logger.error(f"Failed to fetch alerts: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/alerts/search")
def search_alerts(ip: Optional[str] = None, risk_level: Optional[str] = None):
    """Search alerts by criteria"""
    try:
        alerts = db.get_recent_alerts(limit=1000)
        
        if ip:
            alerts = [a for a in alerts if a.get("dst_ip") == ip]
        
        if risk_level:
            alerts = [a for a in alerts if a.get("risk_level") == risk_level]
        
        return alerts
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
def get_stats():
    """Get monitoring statistics"""
    try:
        alerts = db.get_recent_alerts(limit=1000)
        
        risk_counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0, "CRITICAL": 0}
        for alert in alerts:
            risk = alert.get("risk_level", "MEDIUM")
            risk_counts[risk] = risk_counts.get(risk, 0) + 1
        
        return {
            "total_alerts": len(alerts),
            "risk_distribution": risk_counts,
            "monitoring_status": "active"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.api_host, port=settings.api_port)
