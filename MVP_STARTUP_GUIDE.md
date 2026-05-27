# 🚀 Retail AI Platform - MVP Startup Guide

**Status**: MVP Complete - Ready for Testing
**Date**: May 25, 2026
**Version**: 1.0.0

---

## 📋 Quick Reference

| Component | Status | Location | Command |
|-----------|--------|----------|---------|
| **PostgreSQL** | ✓ Required | System | `psql --version` |
| **FastAPI Backend** | ✓ Ready | `backend/` | Terminal 1 |
| **People Counter** | ✓ Ready | `cv/` | Terminal 2 |
| **Angular Dashboard** | ✓ Ready | `retail-dashboard/` | Terminal 3 |
| **Mock Data Generator** | ✓ Optional | `cv/` | Terminal 2 (Alt) |

---

## 🔧 Prerequisites (Verify First)

### 1. PostgreSQL is Running
```powershell
# Check if PostgreSQL is installed and accessible
psql --version

# Expected output: psql (PostgreSQL) 17.9 (or similar)
```

### 2. Verify Python Virtual Environment
```powershell
# From h:\Projects\retail-ai-platform
python --version

# Expected: Python 3.10+
# Expected location: h:\Projects\retail-ai-platform\venv\Scripts\Activate.ps1
```

### 3. Verify Node.js for Angular
```powershell
node --version
npm --version

# Expected: v18.0.0+, npm 9.0.0+
```

---

## ⚙️ Database Setup

### Step 1: Initialize Database

Open **PowerShell** and run:

```powershell
# Navigate to project
cd h:\Projects\retail-ai-platform

# Activate Python environment
& .\venv\Scripts\Activate.ps1

# Test database connection (FastAPI will auto-init on first run)
# This is just to verify PostgreSQL is accessible
psql -U postgres -c "SELECT version();"

# Expected: PostgreSQL 17.9 on Windows ...
```

**If you get a password prompt:**
```
Password for user postgres: 314159
```

**If database creation fails later:**
Create manually:
```powershell
psql -U postgres -c "CREATE DATABASE retail_ai OWNER postgres;"
```

---

## 🎬 Startup Sequence (3 Terminals)

### Terminal 1: FastAPI Backend

```powershell
# Navigate to project root
cd h:\Projects\retail-ai-platform

# Activate environment
& .\venv\Scripts\Activate.ps1

# Navigate to backend
cd backend

# Start FastAPI server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
✓ Database initialized successfully
```

**If database fails to create:**
```
✗ Database connection failed: ...
```
→ Check PostgreSQL is running and credentials are correct

**Verify Backend is Running:**
Open browser: http://localhost:8000/docs

---

### Terminal 2A: YOLO People Counter (Webcam Mode)

```powershell
# Navigate to project root
cd h:\Projects\retail-ai-platform

# Activate environment
& .\venv\Scripts\Activate.ps1

# Navigate to CV module
cd cv

# Start people counter
python people_counter.py
```

**Expected Output:**
```
2024-05-25 14:30:00 - INFO - ✓ YOLO model loaded: yolov8n.pt
2024-05-25 14:30:02 - INFO - ✓ Webcam initialized
2024-05-25 14:30:05 - INFO - Detection sent: 5 people
```

**If webcam fails:**
```
✗ Webcam initialization failed: Cannot open webcam
```
→ Use mock data generator instead (see Terminal 2B)

**Exit**: Press 'q' in the window

---

### Terminal 2B: Mock Data Generator (Fallback)

Use this if you don't have a webcam or it's not working.

```powershell
# Navigate to project root
cd h:\Projects\retail-ai-platform

# Activate environment
& .\venv\Scripts\Activate.ps1

# Navigate to CV module
cd cv

# Start mock data generator
python mock_data_generator.py
```

**Expected Output:**
```
2024-05-25 14:35:00 - INFO - Starting mock data generator...
2024-05-25 14:35:02 - INFO - ✓ Mock detection sent: 23 people (confidence: 0.87)
2024-05-25 14:35:04 - INFO - ✓ Mock detection sent: 24 people (confidence: 0.89)
```

**Exit**: Press Ctrl+C

---

### Terminal 3: Angular Dashboard

```powershell
# Navigate to Angular project
cd h:\Projects\retail-ai-platform\retail-dashboard

# Install dependencies (first time only)
npm install

# Start development server
npm start
```

**Expected Output:**
```
✔ browser application bundle generation complete
✔ Compiled successfully

Application bundle generated successfully
```

**Open Dashboard:**
Navigate to: http://localhost:4200

---

## 📊 Dashboard Verification

### What to See:

1. **Real-Time Metrics**
   - Current Crowd: Shows live people count (updates every 3 seconds)
   - Congestion Level: Color-coded (Green/Orange/Red)
   - Average, Peak, Detection Count

2. **Recent Detections Table**
   - Shows last 50 detections
   - Timestamp, People Count, Confidence, Level, Source

3. **Alerts Section**
   - Shows active alerts (updates every 5 seconds)
   - Alert type, severity, count at time of alert

4. **Historical Trends**
   - Will populate after 1 hour of operation
   - Shows hourly aggregations

### System Status Indicator
- **Online (Green ●)**: Backend connected
- **Offline (Red ●)**: Backend unreachable

---

## 🧪 Testing the Pipeline

### Test 1: Data Flow (5 min)

```
✓ People Counter running (Terminal 2)
✓ Backend API responding (Terminal 1)
✓ Dashboard showing live data (Browser)
✓ Detections appearing in table (within 10 seconds)
```

**To Verify:**
1. Open http://localhost:4200
2. Check "Current Crowd" metric updates
3. Check "Recent Detections" table has entries
4. Check timestamp updates every 2-3 seconds

---

### Test 2: Backend API (via Postman/curl)

```powershell
# Test POST endpoint (send a detection)
curl -X POST "http://localhost:8000/api/detections?people_count=25&confidence=0.85&source=test"

# Test GET endpoint (retrieve detections)
curl "http://localhost:8000/api/detections?limit=10&hours=1"

# Test analytics endpoint
curl "http://localhost:8000/api/analytics/realtime"

# Test alerts endpoint
curl "http://localhost:8000/api/alerts"

# Test health endpoint
curl "http://localhost:8000/api/health"
```

---

### Test 3: Triggering Alerts

Mock a high crowd scenario:

```powershell
# In Terminal 2, while any generator is running, observe:
# When people_count > 45, an alert is created automatically

# Or manually POST:
curl -X POST "http://localhost:8000/api/detections?people_count=50&confidence=0.90&source=test"

# Check dashboard - Alert appears in "Alerts & Events" section
```

---

## 🐛 Troubleshooting

### Problem: Backend fails to start
```
Error: could not translate host name "localhost" to address
```
**Solution**: PostgreSQL not running. Start PostgreSQL service.

### Problem: Webcam not detected
```
✗ Webcam initialization failed: Cannot open webcam
```
**Solution**: Use mock data generator instead:
```powershell
python mock_data_generator.py
```

### Problem: Dashboard shows "Cannot connect to backend"
**Check:**
1. Is Terminal 1 (Backend) running?
2. Is it showing "Uvicorn running on http://0.0.0.0:8000"?
3. Try: http://localhost:8000/docs (should show API docs)

### Problem: No data appearing in dashboard
**Check:**
1. Is people_counter.py or mock_data_generator.py running?
2. Check Terminal 2 - should show "Detection sent" messages
3. Check browser console (F12) for errors
4. Verify backend is responding: `curl http://localhost:8000/api/health`

### Problem: Dashboard stuck on "Loading"
**Solution:**
1. Hard refresh: Ctrl+Shift+R (or Cmd+Shift+R)
2. Clear browser cache
3. Check browser console for errors (F12 → Console)

---

## 📈 Data Collection Patterns

### Mock Data Generator Behavior

The mock generator simulates realistic store traffic:

| Hour | Pattern | Range |
|------|---------|-------|
| 6 AM - 10 AM | Morning rush | 15-35 people |
| 10 AM - 2 PM | Mid-day | 20-40 people |
| 2 PM - 6 PM | Afternoon peak | 30-50 people |
| 6 PM - 9 PM | Evening | 25-45 people |
| 9 PM - 6 AM | Night | 5-15 people |

---

## 🔄 Real-Time Updates

### Update Intervals
- **Real-Time Metrics**: Every 3 seconds
- **Recent Detections**: Every 4 seconds
- **Alerts**: Every 5 seconds
- **Historical Trends**: Loads on dashboard init (auto-updated hourly)

### API Polling
All dashboard data is fetched via polling (not WebSockets for MVP).

---

## 🛑 Stopping the System

### Graceful Shutdown

1. **Dashboard (Terminal 3)**: Press Ctrl+C
2. **People Counter (Terminal 2)**: Press 'q' in window
3. **Backend (Terminal 1)**: Press Ctrl+C

---

## 📝 Next Steps After MVP Verification

Once you confirm the pipeline works:

### Phase 2: Production Hardening
- [ ] Add JWT authentication
- [ ] Create unit tests
- [ ] Add input validation
- [ ] Error handling improvements
- [ ] Logging enhancements

### Phase 3: Advanced Features
- [ ] WebSocket real-time updates
- [ ] Chart.js visualizations
- [ ] Heatmaps of store traffic
- [ ] AI-generated operational insights
- [ ] Export analytics reports

### Phase 4: Deployment
- [ ] Docker containerization
- [ ] Docker Compose orchestration
- [ ] CI/CD pipeline setup
- [ ] Production database backup

---

## 📞 Quick Help

**Database Issues?**
```powershell
# Check PostgreSQL status (Windows)
Get-Service postgresql*

# Start PostgreSQL manually
net start postgresql-x64-17
```

**Need to reset database?**
```powershell
psql -U postgres -c "DROP DATABASE retail_ai;"
psql -U postgres -c "CREATE DATABASE retail_ai OWNER postgres;"
```

**Want to see FastAPI docs?**
Visit: http://localhost:8000/docs

**Want to see API errors?**
In Terminal 1 (Backend), look for error messages.
Backend stdout will show detailed logs.

---

## ✅ System Ready!

All components are built and configured.
Follow the **Startup Sequence** above to run the MVP.

**Questions or issues?** Check the troubleshooting section.

Good luck! 🚀
