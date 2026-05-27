from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from datetime import datetime, timedelta
import asyncio
import logging

from database import engine, SessionLocal, get_db, init_db, Base
import models
from models import DetectionEvent, HourlyAnalytics, AlertLog, SystemMetric
from utils import (
    calculate_congestion_level, 
    should_trigger_alert, 
    get_time_bucket,
    format_detection_response,
    format_analytics_response
)
Base.metadata.create_all(bind=engine)
# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Retail AI Backend",
    description="Real-time retail analytics and people counting API",
    version="1.0.0"
)

# Add CORS middleware for Angular dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup"""
    logger.info("Starting application...")
    db_initialized = init_db()
    if not db_initialized:
        logger.error("Failed to initialize database!")
    else:
        logger.info("Database initialized successfully")

# ============================================================================
# DETECTION ENDPOINTS - Core data ingestion from YOLO
# ============================================================================

@app.post("/api/detections")
def post_detection(
    people_count: int,
    confidence: float = 0.0,
    source: str = "webcam",
    db: Session = Depends(get_db)
):
    """
    Store a new detection event from YOLO.
    
    Args:
        people_count: Number of people detected
        confidence: Detection confidence score
        source: "webcam" or "csv_mock"
        
    Returns:
        Stored detection event
    """
    try:
        # Create detection event
        detection = DetectionEvent(
            people_count=people_count,
            confidence=confidence,
            source=source,
            is_real=(source == "webcam")
        )
        db.add(detection)
        db.commit()
        db.refresh(detection)
        
        logger.info(f"Detection stored: {people_count} people, confidence: {confidence}")
        
        # Check if alert should be triggered
        if should_trigger_alert(people_count):
            alert = AlertLog(
                alert_type="congestion" if people_count > 45 else "anomaly",
                severity="high" if people_count > 45 else "medium",
                message=f"High crowd count detected: {people_count} people",
                people_count_at_alert=people_count
            )
            db.add(alert)
            db.commit()
        
        return format_detection_response(detection)
    
    except Exception as e:
        db.rollback()
        logger.error(f"Error storing detection: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/detections")
def get_detections(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    hours: int = Query(24, description="Get detections from last N hours"),
    db: Session = Depends(get_db)
):
    """
    Retrieve recent detection events.
    
    Args:
        limit: Max number of results
        offset: Pagination offset
        hours: Get detections from last N hours
        
    Returns:
        List of detection events
    """
    try:
        since = datetime.utcnow() - timedelta(hours=hours)
        
        detections = db.query(DetectionEvent)\
            .filter(DetectionEvent.timestamp >= since)\
            .order_by(desc(DetectionEvent.timestamp))\
            .offset(offset)\
            .limit(limit)\
            .all()
        
        total = db.query(func.count(DetectionEvent.id))\
            .filter(DetectionEvent.timestamp >= since)\
            .scalar()
        
        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "detections": [format_detection_response(d) for d in detections]
        }
    except Exception as e:
        logger.error(f"Error retrieving detections: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# ANALYTICS ENDPOINTS - Aggregated insights
# ============================================================================

@app.get("/api/analytics/realtime")
def get_realtime_analytics(db: Session = Depends(get_db)):
    """
    Get real-time analytics (last hour).
    
    Returns:
        Current crowd metrics and status
    """
    try:
        since = datetime.utcnow() - timedelta(hours=1)
        
        # Query last hour of data
        detections = db.query(DetectionEvent)\
            .filter(DetectionEvent.timestamp >= since)\
            .all()
        
        if not detections:
            return {
                "status": "no_data",
                "current_people_count": 0,
                "average_count": 0,
                "max_count": 0,
                "min_count": 0,
                "congestion_level": "Unknown",
                "detection_count": 0,
                "avg_confidence": 0
            }
        
        counts = [d.people_count for d in detections]
        confidences = [d.confidence for d in detections]
        
        return {
            "status": "active",
            "current_people_count": detections[-1].people_count if detections else 0,
            "last_detection_time": detections[-1].timestamp.isoformat() if detections else None,
            "average_count": round(sum(counts) / len(counts), 2),
            "max_count": max(counts),
            "min_count": min(counts),
            "congestion_level": calculate_congestion_level(detections[-1].people_count),
            "detection_count": len(detections),
            "avg_confidence": round(sum(confidences) / len(confidences), 2) if confidences else 0
        }
    except Exception as e:
        logger.error(f"Error getting realtime analytics: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/analytics/hourly")
def get_hourly_analytics(
    days: int = Query(7, ge=1, le=30, description="Get analytics for last N days"),
    db: Session = Depends(get_db)
):
    """
    Get hourly aggregated analytics.
    
    Args:
        days: Number of days to retrieve
        
    Returns:
        Hourly analytics and trends
    """
    try:
        since = datetime.utcnow() - timedelta(days=days)
        
        analytics = db.query(HourlyAnalytics)\
            .filter(HourlyAnalytics.hour >= since)\
            .order_by(desc(HourlyAnalytics.hour))\
            .all()
        
        return {
            "days": days,
            "total_hours": len(analytics),
            "analytics": [format_analytics_response(a) for a in analytics]
        }
    except Exception as e:
        logger.error(f"Error getting hourly analytics: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# ALERTS ENDPOINT - Operational insights
# ============================================================================

@app.get("/api/alerts")
def get_alerts(
    limit: int = Query(50, ge=1, le=500),
    resolved: bool = Query(False, description="Get unresolved alerts only"),
    db: Session = Depends(get_db)
):
    """
    Get recent alerts and operational insights.
    
    Args:
        limit: Max number of alerts
        resolved: Filter by resolved status
        
    Returns:
        List of recent alerts
    """
    try:
        query = db.query(AlertLog)
        
        if not resolved:
            query = query.filter(AlertLog.resolved == False)
        
        alerts = query\
            .order_by(desc(AlertLog.timestamp))\
            .limit(limit)\
            .all()
        
        return {
            "total": len(alerts),
            "alerts": [
                {
                    "id": a.id,
                    "timestamp": a.timestamp.isoformat(),
                    "alert_type": a.alert_type,
                    "severity": a.severity,
                    "message": a.message,
                    "people_count": a.people_count_at_alert,
                    "ai_response": a.ai_response,
                    "resolved": a.resolved
                }
                for a in alerts
            ]
        }
    except Exception as e:
        logger.error(f"Error getting alerts: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# HEALTH ENDPOINTS - System monitoring
# ============================================================================

@app.get("/api/health")
def health_check(db: Session = Depends(get_db)):
    """
    Check system health status.
    
    Returns:
        System health metrics
    """
    try:
        # Check database connection
        db.execute("SELECT 1")
        db_status = "healthy"
    except Exception as e:
        logger.error(f"Database health check failed: {e}")
        db_status = "error"
    
    return {
        "status": db_status,
        "timestamp": datetime.utcnow().isoformat(),
        "database": db_status,
        "api": "healthy"
    }

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Retail AI Backend Running",
        "version": "1.0.0",
        "endpoints": {
            "detections": "/api/detections",
            "analytics": "/api/analytics/realtime",
            "hourly": "/api/analytics/hourly",
            "alerts": "/api/alerts",
            "health": "/api/health",
            "docs": "/docs"
        }
    }