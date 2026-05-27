# 🏗️ System Architecture & Testing Guide

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                      RETAIL AI PLATFORM MVP                         │
└─────────────────────────────────────────────────────────────────────┘

REAL-TIME DATA SOURCES
┌──────────────────┐         ┌──────────────────┐
│   USB Webcam     │         │  Mock Data Gen   │
│   (YOLOv8)       │         │  (CSV Fallback)  │
└────────┬─────────┘         └────────┬─────────┘
         │                            │
         └────────────┬───────────────┘
                      │
                      ▼
            ┌─────────────────┐
            │ people_counter. │
            │      py or      │
            │ mock_generator. │
            │      py         │
            └────────┬────────┘
                     │
            POST /api/detections
                     │
                     ▼
    ┌────────────────────────────────┐
    │    FastAPI Backend (Port 8000) │
    │  - main.py                     │
    │  - models.py (4 tables)        │
    │  - database.py (PostgreSQL)    │
    │  - utils.py (business logic)   │
    └────────────────┬───────────────┘
                     │
           ┌─────────┴─────────┐
           │                   │
      Store Data          Return Response
           │                   │
           ▼                   ▼
    ┌──────────────┐  ┌─────────────────┐
    │ PostgreSQL   │  │ JSON Response   │
    │ Database     │  │ + Auto Alerts   │
    │              │  └────────┬────────┘
    │ Tables:      │           │
    │  • Detect    │    GET /api/analytics/*
    │  • Hourly    │    GET /api/detections
    │  • Alerts    │    GET /api/alerts
    │  • Metrics   │           │
    └──────────────┘           ▼
                    ┌──────────────────────┐
                    │ Angular Dashboard    │
                    │ (Port 4200)          │
                    │                      │
                    │ • Real-time metrics  │
                    │ • Recent detections  │
                    │ • Alert feed         │
                    │ • Historical trends  │
                    │                      │
                    │ AUTO-POLLING:        │
                    │ • Every 3-5 sec      │
                    │ • Auto-updates UI    │
                    │ • Color-coded alerts │
                    └──────────────────────┘
                              │
                              ▼
                    📊 Dashboard Display
                    (Browser: Port 4200)
```

---

## Component Interaction Flow

### 1. Detection Capture → Storage
```
YOLO/Mock Generator
       │
       ├─ Detects people: 25 people
       ├─ Confidence: 0.87
       └─ Creates HTTP POST request
              │
              ▼
         Backend API
              │
              ├─ Validates input
              ├─ Creates DetectionEvent record
              ├─ Checks: Is count > 45? → Create Alert
              ├─ Returns: detection JSON
              └─ HTTP 200 OK
                     │
                     ▼
              PostgreSQL Storage
```

### 2. Analytics Aggregation
```
Backend queries DetectionEvent table:
         │
    ┌────┴────┐
    │          │
   Real-time   Historical
   (1 hour)    (7 days)
    │          │
    ├─ Avg     ├─ Hourly buckets
    ├─ Max     ├─ Aggregated stats
    ├─ Min     ├─ Congestion levels
    └─ Count   └─ Trends
```

### 3. Dashboard Real-Time Display
```
Angular Component
       │
       ├─ On init: Load historical data
       │
       ├─ Start polling:
       │  ├─ Every 3 sec: Fetch real-time
       │  ├─ Every 4 sec: Fetch detections
       │  └─ Every 5 sec: Fetch alerts
       │
       ├─ Update BehaviorSubjects
       │
       └─ Re-render UI with new data
```

---

## API Endpoints Reference

### Detection Management

**POST** `/api/detections`
```
Query Parameters:
  - people_count: int (required)
  - confidence: float 0-1 (default: 0.0)
  - source: string (default: "webcam")

Response:
{
  "id": 1,
  "timestamp": "2024-05-25T14:30:45.123Z",
  "people_count": 25,
  "confidence": 0.87,
  "source": "webcam",
  "is_real": true,
  "congestion_level": "Moderate"
}
```

**GET** `/api/detections`
```
Query Parameters:
  - limit: int 1-1000 (default: 100)
  - offset: int (default: 0)
  - hours: int (default: 24)

Response:
{
  "total": 150,
  "limit": 100,
  "offset": 0,
  "detections": [ {...}, {...}, ... ]
}
```

### Analytics

**GET** `/api/analytics/realtime`
```
Response:
{
  "status": "active",
  "current_people_count": 25,
  "last_detection_time": "2024-05-25T14:30:45.123Z",
  "average_count": 22.5,
  "max_count": 35,
  "min_count": 10,
  "congestion_level": "Moderate",
  "detection_count": 30,
  "avg_confidence": 0.85
}
```

**GET** `/api/analytics/hourly`
```
Query Parameters:
  - days: int 1-30 (default: 7)

Response:
{
  "days": 7,
  "total_hours": 24,
  "analytics": [
    {
      "hour": "2024-05-25T13:00:00.000Z",
      "average_people_count": 22.3,
      "max_people_count": 35,
      "min_people_count": 10,
      "detection_count": 30,
      "avg_confidence": 0.85,
      "congestion_level": "Moderate"
    },
    ...
  ]
}
```

### Alerts

**GET** `/api/alerts`
```
Query Parameters:
  - limit: int 1-500 (default: 50)
  - resolved: bool (default: false)

Response:
{
  "total": 3,
  "alerts": [
    {
      "id": 1,
      "timestamp": "2024-05-25T14:30:45.123Z",
      "alert_type": "congestion",
      "severity": "high",
      "message": "High crowd count detected: 50 people",
      "people_count": 50,
      "ai_response": null,
      "resolved": false
    },
    ...
  ]
}
```

### Health

**GET** `/api/health`
```
Response:
{
  "status": "healthy",
  "timestamp": "2024-05-25T14:30:45.123Z",
  "database": "healthy",
  "api": "healthy"
}
```

---

## Alert Trigger Rules

| Condition | Alert Type | Severity | Auto-Triggered |
|-----------|-----------|----------|----------------|
| people_count > 45 | congestion | high | ✅ Yes |
| people_count > 35 && prev < 35 | anomaly | medium | ✅ Yes |
| Large drop in count | anomaly | medium | ✅ Yes |
| Manual POST trigger | custom | varies | ❌ No |

---

## Database Schema Overview

### DetectionEvent Table
```sql
CREATE TABLE detection_events (
  id INTEGER PRIMARY KEY,
  timestamp DATETIME DEFAULT now(),
  people_count INTEGER NOT NULL,
  confidence FLOAT DEFAULT 0.0,
  frame_image BYTEA,           -- Optional frame storage
  source VARCHAR DEFAULT 'webcam',
  is_real BOOLEAN DEFAULT true
);
```

### HourlyAnalytics Table
```sql
CREATE TABLE hourly_analytics (
  id INTEGER PRIMARY KEY,
  hour DATETIME UNIQUE,
  average_people_count FLOAT,
  max_people_count INTEGER,
  min_people_count INTEGER,
  detection_count INTEGER,
  avg_confidence FLOAT,
  congestion_level VARCHAR
);
```

### AlertLog Table
```sql
CREATE TABLE alert_logs (
  id INTEGER PRIMARY KEY,
  timestamp DATETIME DEFAULT now(),
  alert_type VARCHAR,
  severity VARCHAR,
  message TEXT,
  people_count_at_alert INTEGER,
  ai_response TEXT,
  resolved BOOLEAN DEFAULT false
);
```

### SystemMetric Table
```sql
CREATE TABLE system_metrics (
  id INTEGER PRIMARY KEY,
  timestamp DATETIME DEFAULT now(),
  metric_type VARCHAR,
  status VARCHAR,
  details TEXT
);
```

---

## Testing Scenarios

### Scenario 1: Normal Operation (20 min)
```
1. Start all 3 terminals
2. Observe metrics updating every 3 seconds
3. Watch detection table populate
4. Verify no errors in backend logs
5. Expected: Smooth real-time updates
```

### Scenario 2: Trigger Alert (5 min)
```
1. In Terminal 2, manually test high count:
   curl -X POST "http://localhost:8000/api/detections?people_count=50&confidence=0.90"

2. Check Dashboard alerts section
3. Should show NEW alert with "HIGH" severity
4. Alert message: "High crowd count detected: 50 people"
```

### Scenario 3: Historical Data (after 1 hour)
```
1. Let system run for 60+ minutes
2. Refresh Dashboard
3. Check "Historical Trends" section
4. Should show hourly aggregations
5. Verify average, peak, min calculations
```

### Scenario 4: Fallback Testing (5 min)
```
1. Stop people_counter.py (press 'q')
2. Start mock_data_generator.py
3. Verify data still flows to backend
4. Check dashboard updates normally
5. Note: source = "csv_mock" in detections table
```

---

## Performance Expectations

### Response Times
| Endpoint | Typical Response | SLA |
|----------|-----------------|-----|
| POST /api/detections | < 50ms | < 100ms |
| GET /api/analytics/realtime | < 100ms | < 200ms |
| GET /api/detections (100 rows) | < 150ms | < 300ms |
| Dashboard page load | 1-2 sec | < 5 sec |
| Real-time metric update | 3-5 sec | 10 sec max |

### Resource Usage (Expected)
- **Backend**: ~100-150 MB RAM
- **Database**: ~50 MB (first hour)
- **Dashboard**: ~30-50 MB (browser)
- **CPU**: <5% idle, <20% during polling
- **Disk**: ~100 MB for 1 hour of data

---

## Troubleshooting Matrix

| Issue | Cause | Solution |
|-------|-------|----------|
| Backend won't start | PostgreSQL offline | Start PostgreSQL service |
| Port 8000 in use | Another app using it | `netstat -ano \| findstr :8000` |
| Dashboard blank | Backend not running | Start Backend (Terminal 1) |
| No detections | CV module not running | Start people_counter.py (Terminal 2) |
| Database error | Bad credentials | Check database.py, use defaults or .env |
| Dashboard stuck loading | Network timeout | Check browser console (F12) |
| Alerts not appearing | Count not > 45 | Use mock_data_generator or manual POST |
| Historical data empty | < 1 hour runtime | Wait 60+ minutes or check hourly_analytics |

---

## Performance Optimization Tips

For MVP, these are sufficient. For production:

1. **API Optimization**
   - Add response caching
   - Implement pagination limits
   - Use database indexes
   - Add query result limits

2. **Frontend Optimization**
   - Reduce polling frequency
   - Implement WebSockets
   - Add virtual scrolling for tables
   - Lazy load historical data

3. **Database Optimization**
   - Archive old data
   - Add retention policies
   - Partitioning by date
   - Query optimization

4. **Deployment Optimization**
   - Docker containers
   - Load balancing
   - Database replication
   - CDN for static assets

---

## Next Milestones

**MVP Complete**: Yes ✅

**Next Phase**: Production Hardening
- [ ] Unit tests (90%+ coverage)
- [ ] Integration tests
- [ ] Load testing
- [ ] Security audit
- [ ] Performance tuning

**Timeline to Production**: 2-3 weeks with current team velocity

---

## Quick Start (Copy-Paste Ready)

**Terminal 1 - Backend:**
```powershell
cd h:\Projects\retail-ai-platform\backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Data (Choose One):**
```powershell
# Option A: Real webcam
cd h:\Projects\retail-ai-platform\cv
python people_counter.py

# Option B: Mock data
cd h:\Projects\retail-ai-platform\cv
python mock_data_generator.py
```

**Terminal 3 - Dashboard:**
```powershell
cd h:\Projects\retail-ai-platform\retail-dashboard
npm start
```

**Browser:**
```
http://localhost:4200
```

---

**Ready to Deploy MVP!** 🚀
