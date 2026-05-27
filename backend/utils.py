from datetime import datetime, timedelta
from typing import Optional

def calculate_congestion_level(people_count: int) -> str:
    """
    Determine congestion level based on people count.
    
    Args:
        people_count: Number of people detected
        
    Returns:
        Congestion level: "Low", "Moderate", or "High"
    """
    if people_count < 15:
        return "Low"
    elif people_count < 35:
        return "Moderate"
    else:
        return "High"

def get_congestion_severity(people_count: int) -> str:
    """
    Determine if an alert should be triggered.
    
    Args:
        people_count: Number of people detected
        
    Returns:
        Severity level: "low", "medium", or "high"
    """
    if people_count < 10:
        return "low"  # Unusually low
    elif people_count < 15:
        return "low"
    elif people_count < 35:
        return "low"  # Normal
    elif people_count < 45:
        return "medium"  # Warning
    else:
        return "high"  # Critical

def should_trigger_alert(people_count: int, prev_count: Optional[int] = None) -> bool:
    """
    Determine if an alert should be triggered based on current count.
    
    Args:
        people_count: Current people count
        prev_count: Previous people count for trend detection
        
    Returns:
        True if alert should be triggered
    """
    # Alert if count exceeds safe threshold
    if people_count > 45:
        return True
    
    # Alert for unusual drops (potential issue)
    if prev_count and prev_count > 30 and people_count < 5:
        return True
    
    return False

def get_time_bucket(dt: datetime, bucket: str = "hour") -> datetime:
    """
    Get the start time of a time bucket.
    
    Args:
        dt: Datetime to bucket
        bucket: "hour", "day", "week"
        
    Returns:
        Start datetime of the bucket
    """
    if bucket == "hour":
        return dt.replace(minute=0, second=0, microsecond=0)
    elif bucket == "day":
        return dt.replace(hour=0, minute=0, second=0, microsecond=0)
    elif bucket == "week":
        start = dt.replace(hour=0, minute=0, second=0, microsecond=0)
        return start - timedelta(days=start.weekday())
    else:
        return dt

def format_detection_response(detection):
    """Format detection event for API response"""
    return {
        "id": detection.id,
        "timestamp": detection.timestamp.isoformat(),
        "people_count": detection.people_count,
        "confidence": detection.confidence,
        "source": detection.source,
        "is_real": detection.is_real,
        "congestion_level": calculate_congestion_level(detection.people_count)
    }

def format_analytics_response(analytics):
    """Format hourly analytics for API response"""
    return {
        "id": analytics.id,
        "hour": analytics.hour.isoformat(),
        "average_people_count": round(analytics.average_people_count, 2),
        "max_people_count": analytics.max_people_count,
        "min_people_count": analytics.min_people_count,
        "detection_count": analytics.detection_count,
        "avg_confidence": round(analytics.avg_confidence, 2),
        "congestion_level": analytics.congestion_level
    }
