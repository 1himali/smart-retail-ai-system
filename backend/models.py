from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, LargeBinary
from sqlalchemy.sql import func
from database import Base
from datetime import datetime

class DetectionEvent(Base):
    """Stores individual YOLO detection results"""
    __tablename__ = "detection_events"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    people_count = Column(Integer, nullable=False)
    confidence = Column(Float, default=0.0)
    frame_image = Column(LargeBinary, nullable=True)  # Optional: store frame for replay
    source = Column(String, default="webcam")  # "webcam" or "csv_mock"
    is_real = Column(Boolean, default=True)  # True if from webcam, False if mock data

    def __repr__(self):
        return f"<DetectionEvent(id={self.id}, people_count={self.people_count}, timestamp={self.timestamp})>"


class HourlyAnalytics(Base):
    """Stores hourly aggregated analytics"""
    __tablename__ = "hourly_analytics"

    id = Column(Integer, primary_key=True, index=True)
    hour = Column(DateTime, index=True, unique=True)
    average_people_count = Column(Float)
    max_people_count = Column(Integer)
    min_people_count = Column(Integer)
    detection_count = Column(Integer)
    avg_confidence = Column(Float)
    congestion_level = Column(String)  # "Low", "Moderate", "High"
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<HourlyAnalytics(hour={self.hour}, avg={self.average_people_count})>"


class AlertLog(Base):
    """Stores AI-generated alerts and operational insights"""
    __tablename__ = "alert_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    alert_type = Column(String)  # "congestion", "low_traffic", "anomaly", "insight"
    severity = Column(String)  # "low", "medium", "high"
    message = Column(Text)
    people_count_at_alert = Column(Integer)
    ai_response = Column(Text, nullable=True)  # AI-generated insight
    resolved = Column(Boolean, default=False)

    def __repr__(self):
        return f"<AlertLog(id={self.id}, type={self.alert_type}, severity={self.severity})>"


class SystemMetric(Base):
    """Stores system health metrics"""
    __tablename__ = "system_metrics"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    metric_type = Column(String)  # "webcam_status", "db_status", "api_health"
    status = Column(String)  # "healthy", "warning", "error"
    details = Column(Text, nullable=True)

    def __repr__(self):
        return f"<SystemMetric(type={self.metric_type}, status={self.status})>"