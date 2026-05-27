# Retail AI Platform

A comprehensive real-time analytics platform for retail environments using computer vision, LLMs, and AI-powered insights. Monitor store traffic, detect congestion patterns, and receive intelligent alerts powered by machine learning and agentic systems.

**Built with:** Python, Node.js, Angular, PostgreSQL, YOLOv8, Ollama LLM, Multi-Agent Architecture  
**By:** IntersectIQ

## Overview

The Retail AI Platform combines YOLO-based computer vision with real-time analytics, retrieval-augmented generation (RAG), and a modern full-stack dashboard to provide retailers with actionable insights into store traffic patterns. The system processes video streams, counts visitors, generates analytics, and delivers intelligent alerts through a coordinated multi-agent system powered by large language models.

## Key Features

- **Real-Time Computer Vision**: YOLOv8-based CNN for accurate visitor counting and people detection
- **Intelligent Agentic System**: Multi-agent architecture for coordinated monitoring, alerting, and incident management
- **LLM-Powered Alerts**: Ollama integration with Llama3 for contextual alert generation and operational recommendations
- **Live Dashboard**: Modern Angular-based full-stack UI with real-time metrics and historical trends
- **Statistical Analytics**: Quantitative data analysis with trend prediction and peak hour optimization
- **RAG System**: Retrieval-augmented generation for knowledge-based alert generation and content creation
- **Synthetic Data Generation**: ML-based synthetic data creation for testing and validation
- **Relational Database**: PostgreSQL (RDBMS) backend for reliable data persistence and complex queries
- **RESTful API**: Comprehensive API with Python FastAPI for seamless integration
- **Real-World Optimization**: Statistical analysis for operational efficiency and staffing recommendations

## Technology Stack

### Full Stack Development
- **Backend**: FastAPI 0.136.1 - Modern async Python web framework with RESTful API design
- **Frontend**: Angular 21.2.12 - Full-stack TypeScript framework with Server-Side Rendering (SSR)
- **Runtime**: Node.js + npm for build tools and package management
- **Language**: Python 3.10+ for backend services and ML pipelines

### Database & Storage
- **Relational Database (RDBMS)**: PostgreSQL 17.9 with SQLAlchemy ORM for structured data
- **ORM**: SQLAlchemy - Declarative ORM for database abstraction and query management
- **Data Format**: CSV, JSON for structured and semi-structured data

### Computer Vision & Neural Networks
- **Object Detection**: YOLOv8 - State-of-the-art CNN for real-time people detection
- **Vision Framework**: OpenCV - Computer vision library for image/video processing
- **Edge Computing**: Jetson-ready architecture for edge deployment (YOLOv8 optimized)
- **Video Processing**: DeepStream-compatible pipeline design for multi-stream support

### Artificial Intelligence & LLM
- **Large Language Models**: Ollama with Llama3 for intelligent alert generation and reasoning
- **RAG System**: Retrieval-Augmented Generation for knowledge-based content generation
- **Multi-Agent Architecture**: Coordinated agent system with reasoning and orchestration
- **AI Content Generation**: LLM-based alert generation with operational recommendations
- **Model Validation**: Alert quality assessment and response validation

### Data Science & Analytics
- **Statistical Analysis**: Pandas/NumPy for quantitative data analysis and optimization
- **Trend Prediction**: Time-series analysis for peak hour detection and traffic forecasting
- **Real-World Optimization**: Staffing recommendations based on crowd analytics
- **Synthetic Data Creation**: Realistic mock data generation for model testing and validation
- **Data Visualization**: RxJS observables for real-time data streaming to frontend

### Reactive Programming
- **RxJS**: Reactive extensions for handling real-time data streams
- **Observables**: BehaviorSubjects for managing state and subscriptions
- **Async Patterns**: Promise-based fetch and setInterval polling for live updates

### System Architecture
- **Python venv**: Virtual environment for isolated Python dependencies
- **ASGI Server**: Uvicorn for production-grade async web serving
- **Monitoring**: Multi-agent system for health monitoring and alert coordination

## Project Structure

```
retail-ai-platform/
├── backend/                  # Full-Stack Python Backend (FastAPI + SQLAlchemy)
│   ├── main.py              # RESTful API endpoints and server configuration
│   ├── database.py          # RDBMS connection management (PostgreSQL)
│   ├── models.py            # SQLAlchemy ORM models for data persistence
│   └── requirements.txt      # Python dependencies
├── retail-dashboard/         # Full-Stack Angular Frontend (TypeScript + RxJS)
│   ├── src/
│   │   ├── app/
│   │   │   ├── app.ts       # Root component with real-time subscriptions
│   │   │   ├── app.html     # Dashboard template with data bindings
│   │   │   ├── services/
│   │   │   │   └── api.ts   # API communication with BehaviorSubjects
│   │   │   └── server.ts    # Server-side rendering bootstrap
│   │   ├── main.ts          # Angular entry point
│   │   └── main.server.ts   # SSR entry point
│   ├── angular.json         # Build configuration
│   ├── tsconfig.json        # TypeScript configuration
│   └── package.json         # Node.js dependencies
├── cv/                       # Computer Vision Module (YOLOv8 + OpenCV)
│   ├── people_counter.py    # CNN-based YOLO detection pipeline
│   ├── webcam_detection.py  # Real-time video stream processing
│   ├── test_yolo.py         # Model validation and testing utilities
│   ├── mock_data_generator.py # Synthetic data creation for testing
│   └── yolov8n.pt           # Pre-trained YOLOv8 model
├── agents/                   # Multi-Agent System (Agentic Development)
│   ├── coordinator_agent.py # LLM-based agent orchestration with Ollama
│   ├── monitor_agent.py     # Health monitoring agent with reasoning
│   ├── alert_agent.py       # Alert generation with LLM reasoning
│   ├── rule_engine.py       # Business logic for alert thresholds
│   ├── incident_logger.py   # Incident tracking and logging
│   └── incident_log.txt     # Incident history and audit trail
├── analytics/               # Data Science & Analytics Module
│   ├── analyze_data.py      # Statistical analysis and quantitative methods
│   ├── predict_trends.py    # Trend prediction and time-series analysis
│   └── sample_data.csv      # Sample analytics data
├── rag/                      # RAG & LLM Module (AI Content Generation)
│   ├── rag_query.py         # Retrieval-augmented generation engine
│   ├── alert_generator.py   # LLM-based AI content generation
│   ├── basic_llm.py         # Ollama LLM interface
│   └── knowledge.txt        # Knowledge base for RAG system
└── requirements.txt         # Root-level Python dependencies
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

## Technology Implementation by Job Description

### Full Stack Software Development
- **Backend**: FastAPI with async/await patterns for high-performance API serving
- **Frontend**: Angular 21 with TypeScript, Server-Side Rendering, and reactive component architecture
- **Database**: PostgreSQL with SQLAlchemy ORM for object-relational mapping
- **API Integration**: RESTful endpoints for seamless client-server communication

### Computer Vision (CNN, OpenCV, Yolo, DeepStream, Jetson Edge)
- **YOLOv8 Implementation**: Real-time people detection using state-of-the-art convolutional neural networks
- **OpenCV Integration**: Video frame processing, image transformation, and stream handling
- **Model Optimization**: YOLOv8 nano model for edge device deployment (Jetson-compatible architecture)
- **DeepStream Ready**: Pipeline designed for NVIDIA DeepStream integration for multi-stream processing
- **Testing**: `cv/test_yolo.py` for model validation and performance benchmarking

### RAG & Large Language Models
- **Ollama Integration**: Local LLM inference with Llama3 model (`rag/basic_llm.py`)
- **Retrieval-Augmented Generation**: Knowledge base system (`rag/rag_query.py`) for contextual AI responses
- **Alert Generation**: LLM-powered alert creation with operational intelligence (`rag/alert_generator.py`)
- **Knowledge Base**: Structured knowledge store for intelligent reasoning (`rag/knowledge.txt`)

### Agentic Development
- **Multi-Agent System**: Coordinated agent architecture for distributed intelligence
  - **Coordinator Agent** (`agents/coordinator_agent.py`): LLM-based orchestration with reasoning
  - **Monitor Agent** (`agents/monitor_agent.py`): Continuous health monitoring
  - **Alert Agent** (`agents/alert_agent.py`): Intelligent alert generation and processing
- **Agent Communication**: Asynchronous message passing between agents
- **Reasoning Engine**: LLM-based decision making for complex scenarios

### AI Content Generation
- **LLM-Powered Alerts**: Dynamic alert creation with contextual content generation
- **Operational Recommendations**: AI-generated staffing suggestions based on real-time data
- **Incident Descriptions**: Automated incident report generation with reasoning
- **Dynamic Prompting**: Context-aware prompt engineering for LLM responses

### Quant & Statistical Data Analysis
- **Statistical Analysis** (`analytics/analyze_data.py`):
  - Descriptive statistics (mean, median, standard deviation, quartiles)
  - Trend analysis for traffic patterns
  - Peak hour detection and forecasting
- **Optimization**: Staffing level recommendations based on quantitative analysis
- **Real-World Problems**: Traffic pattern optimization for retail operations
- **Time-Series Analysis**: Historical data aggregation and forecasting

### Data Science & Analytics
- **Structured Data**: PostgreSQL tables with normalized schema
- **Unstructured Data**: Video streams processed into structured metrics
- **Feature Engineering**: Detection confidence scores, temporal patterns, crowd density metrics
- **Data Pipeline**: Raw detection events → aggregated analytics → business insights

### AI Model Quality & Validation
- **Model Testing**: `cv/test_yolo.py` for YOLOv8 performance validation
- **Detection Quality Metrics**: Confidence score tracking and filtering
- **Alert Validation**: Rule engine verification for alert accuracy (`agents/rule_engine.py`)
- **Data Quality**: Incident logging system for audit trails (`agents/incident_logger.py`)

### AI Model Synthetic Data Creation
- **Mock Data Generator** (`cv/mock_data_generator.py`):
  - Generates realistic detection events with hour-aware traffic patterns
  - Creates synthetic confidence scores and crowd counts
  - Simulates peak hours and low-traffic periods
- **Testing Framework**: Reliable synthetic data for system validation
- **Performance Testing**: Load testing with realistic data volumes

## API Endpoints & Integration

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
- Mobile app for manager notifications (iOS, Flutter integration planned)
- Predictive traffic forecasting using advanced ML models
- Integration with POS systems for unified retail management
- Machine learning model optimization for Jetson Edge deployment
- Multi-stream DeepStream pipeline for large-scale deployments
- Enhanced RAG with vector databases (OODBMS)

## Notes on Technology Coverage

This project implements the majority of IntersectIQ's core technology stack:

**Implemented:**
- Full Stack Development (Python, Node.js, Angular, PostgreSQL)
- Computer Vision (YOLO, OpenCV, Jetson-ready architecture)
- RAG & LLM (Ollama, Llama3, knowledge base system)
- Data Science & Analytics (Statistical analysis, trend prediction)
- Agentic Development (Multi-agent orchestration, LLM reasoning)
- AI Content Generation (LLM-powered alerts)
- AI Model Quality & Validation (Testing framework, incident logging)
- AI Model Synthetic Data Creation (Realistic mock data generation)
- Quantitative Analysis (Peak hour optimization, staffing recommendations)

**Not Implemented (Future Scope):**
- Mobile Apps (iOS, Flutter) - Planned for alerts notification system
- Object-Oriented Database (OODBMS) - Current architecture uses RDBMS; OODBMS could enhance object storage

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact & Support

For issues, questions, or suggestions, please open an issue on the GitHub repository or contact the development team.

---

**Version**: 1.0.0  
**Last Updated**: May 2026  
**Status**: Production Ready (MVP)  
**Company**: IntersectIQ - Advanced AI and Full-Stack Solutions  
**Technology Showcase**: Demonstrates expertise in Computer Vision, LLM Integration, Agentic Systems, Full-Stack Development, and Quantitative Analytics
