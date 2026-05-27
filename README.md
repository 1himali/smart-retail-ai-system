# Retail AI Platform

A comprehensive real-time analytics platform for retail environments using computer vision and AI-powered insights. Monitor store traffic, detect congestion patterns, and receive intelligent alerts powered by machine learning.

## Overview

The Retail AI Platform combines YOLO-based people detection with real-time analytics and a modern dashboard to provide retailers with actionable insights into store traffic patterns. The system processes video streams, counts visitors, generates analytics, and delivers alerts when conditions warrant attention.

## Key Features

- **Real-Time People Detection**: YOLO-based computer vision for accurate visitor counting
- **Live Dashboard**: Modern Angular-based UI with real-time metrics and historical trends
- **Intelligent Alerts**: Automatic alert generation based on configurable crowd thresholds
- **Analytics Engine**: Historical data analysis with trend prediction and peak hour detection
- **RESTful API**: Comprehensive API for integrating with external systems
- **Database Persistence**: PostgreSQL backend for reliable data storage
- **Multi-Agent Architecture**: Coordinated system for monitoring, alerting, and incident logging

## Technology Stack

### Backend
- **FastAPI 0.136.1**: Modern async Python web framework for the REST API
- **PostgreSQL 17.9**: Relational database for persisting detection events and analytics
- **SQLAlchemy**: ORM for database management and query operations
- **Uvicorn**: ASGI server for running FastAPI applications

### Frontend
- **Angular 21.2.12**: Modern TypeScript framework with Server-Side Rendering (SSR)
- **RxJS**: Reactive programming library for handling real-time data streams
- **TypeScript**: Type-safe JavaScript for robust frontend development
- **CSS Grid/Flexbox**: Modern responsive styling

### Computer Vision & Analytics
- **YOLOv8**: State-of-the-art object detection model for people counting
- **OpenCV**: Computer vision library for video stream processing
- **Pandas/NumPy**: Data analysis and manipulation

### System Architecture
- **Python venv**: Virtual environment for isolated Python dependencies
- **Node.js/npm**: JavaScript package management and build tools

## Project Structure

```
retail-ai-platform/
├── backend/                  # FastAPI application
│   ├── main.py              # API endpoints and server configuration
│   ├── database.py          # PostgreSQL connection and schema
│   ├── models.py            # SQLAlchemy ORM models
│   └── requirements.txt      # Python dependencies
├── retail-dashboard/         # Angular frontend application
│   ├── src/
│   │   ├── app/
│   │   │   ├── app.ts       # Root component with data subscriptions
│   │   │   ├── app.html     # Dashboard template
│   │   │   ├── services/
│   │   │   │   └── api.ts   # API communication service
│   │   │   └── server.ts    # SSR bootstrap
│   │   ├── main.ts          # Angular bootstrap
│   │   └── main.server.ts   # Server-side bootstrap
│   ├── angular.json         # Angular build configuration
│   ├── tsconfig.json        # TypeScript configuration
│   └── package.json         # Node.js dependencies
├── cv/                       # Computer vision module
│   ├── people_counter.py    # YOLO-based detection pipeline
│   ├── webcam_detection.py  # Real-time webcam processing
│   ├── test_yolo.py         # Detection testing utilities
│   └── mock_data_generator.py # Test data generation
├── agents/                   # Multi-agent system
│   ├── coordinator_agent.py # Orchestrates other agents
│   ├── monitor_agent.py     # System health monitoring
│   ├── alert_agent.py       # Alert processing
│   ├── rule_engine.py       # Business logic for alerts
│   ├── incident_logger.py   # Incident tracking
│   └── incident_log.txt     # Incident history
├── analytics/               # Data analysis module
│   ├── analyze_data.py      # Statistical analysis
│   ├── predict_trends.py    # Trend prediction
│   └── sample_data.csv      # Sample analytics data
├── rag/                      # Knowledge base system
│   ├── rag_query.py         # Query engine
│   ├── alert_generator.py   # LLM-based alert generation
│   ├── basic_llm.py         # LLM interface
│   └── knowledge.txt        # Knowledge base
└── requirements.txt         # Root dependencies
```

## Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 17+
- Git

### Backend Setup

1. Clone the repository:
```bash
git clone https://github.com/1himali/smart-retail-ai-system.git
cd smart-retail-ai-system
```

2. Create and activate Python virtual environment:
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate     # Linux/Mac
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Configure database connection in `backend/main.py`:
```python
DATABASE_URL = "postgresql://user:password@localhost:5432/retail_ai"
```

5. Initialize the database:
```bash
cd backend
python -c "from database import Base, SessionLocal; Base.metadata.create_all()"
```

6. Start the backend server:
```bash
python backend/main.py
```
The API will be available at `http://localhost:8000`

### Frontend Setup

1. Install Node.js dependencies:
```bash
cd retail-dashboard
npm install
```

2. Start the development server:
```bash
npm start
```
The dashboard will be available at `http://localhost:4200`

### Data Generation

Start the mock data generator to populate the system with test data:
```bash
python cv/mock_data_generator.py
```

## API Endpoints

### Health & Status
- `GET /api/health` - System health check

### Detection Data
- `GET /api/detections?limit=50&hours=1` - Get recent detections
- `POST /api/detections` - Record a new detection event

### Analytics
- `GET /api/analytics/realtime` - Real-time metrics (current people, congestion level, etc.)
- `GET /api/analytics/hourly` - Historical hourly analytics

### Alerts
- `GET /api/alerts` - Get recent alerts and events

## Configuration

### Alert Thresholds
Configure alert generation in `backend/main.py`:
```python
CROWD_ALERT_THRESHOLD = 45  # Trigger alert when people count exceeds this
```

### Polling Intervals
Frontend polling intervals in `retail-dashboard/src/app/services/api.ts`:
- Analytics: 3 seconds
- Detections: 4 seconds
- Alerts: 5 seconds

### Database Settings
PostgreSQL connection details in `backend/database.py`:
```python
DATABASE_URL = "postgresql://user:password@localhost:5432/retail_ai"
```

## Usage

### Real-Time Monitoring
1. Access the dashboard at `http://localhost:4200`
2. View live metrics including:
   - Current people count
   - Average and peak visitor counts
   - Detection confidence scores
   - Congestion level assessment
   - Real-time event feed

### Viewing Alerts
- Active alerts display in the alerts section
- Historical alert data available via API
- Alerts trigger automatically when thresholds are exceeded

### Historical Analytics
- View hourly trends over the last 7 days
- Analyze peak hours and traffic patterns
- Export data for further analysis

## Development

### Running Tests
```bash
cd retail-dashboard
npm test
```

### Building for Production
```bash
cd retail-dashboard
npm run build
```

Output will be in `dist/` directory ready for deployment.

### Backend Testing
```bash
python backend/main.py  # Verify API starts without errors
curl http://localhost:8000/api/health  # Test API connectivity
```

## System Architecture

```
Video Stream Input
        |
        v
Computer Vision (YOLOv8)
        |
        v
Detection Events
        |
        +---> PostgreSQL Database
        |
        v
Analytics Engine
        |
        +---> Rule Engine (Alert Threshold Check)
        |
        v
FastAPI Backend
        |
        v
Dashboard (Angular Frontend)
        |
        v
Real-Time Display & Alerts
```

## Performance Considerations

- **Detection Rate**: ~1 detection per 2-4 seconds per stream
- **Storage**: ~1KB per detection event
- **API Response Time**: <200ms for typical queries
- **Dashboard Update Frequency**: 3-5 second refresh intervals
- **Scalability**: Single stream recommended; multi-stream requires architecture upgrade

## Troubleshooting

### Dashboard shows "Offline"
1. Verify backend is running: `curl http://localhost:8000/api/health`
2. Check CORS configuration in `backend/main.py`
3. Ensure database connection is active
4. Review browser console for specific errors

### No detections appearing
1. Verify mock data generator is running: `python cv/mock_data_generator.py`
2. Check database connection: `psql -U user -d retail_ai`
3. Verify API endpoint: `curl http://localhost:8000/api/detections`

### Performance issues
1. Reduce polling intervals in `api.ts` if frontend feels sluggish
2. Optimize database queries with proper indexing
3. Consider pagination for large detection datasets

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Future Roadmap

- Multi-camera support for larger retail spaces
- Advanced behavioral analytics (dwell time, heat maps)
- Mobile app for manager notifications
- Predictive traffic forecasting
- Integration with POS systems
- Machine learning model optimization for edge deployment

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact & Support

For issues, questions, or suggestions, please open an issue on the GitHub repository or contact the development team.

---

**Version**: 1.0.0  
**Last Updated**: May 2026  
**Status**: Production Ready (MVP)
