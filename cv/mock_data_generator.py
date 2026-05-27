"""
Mock data generator for testing the system without real webcam.
Generates realistic crowd count variations and sends to backend.
"""

import requests
import random
import time
import logging
from datetime import datetime
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
BACKEND_URL = "http://localhost:8000/api/detections"
INTERVAL = 2  # Send detection every N seconds

def simulate_crowd_pattern():
    """
    Simulate realistic crowd patterns.
    Varies between low, moderate, and high traffic with smooth transitions.
    
    Returns:
        people_count: Simulated people count
    """
    hour = datetime.now().hour
    
    # Define traffic patterns by hour
    if 6 <= hour < 10:
        # Morning rush
        base_count = random.randint(15, 35)
    elif 10 <= hour < 14:
        # Mid-day
        base_count = random.randint(20, 40)
    elif 14 <= hour < 18:
        # Afternoon rush
        base_count = random.randint(30, 50)
    elif 18 <= hour < 21:
        # Evening
        base_count = random.randint(25, 45)
    else:
        # Night/early morning
        base_count = random.randint(5, 15)
    
    # Add some randomness
    variation = random.randint(-5, 5)
    people_count = max(0, base_count + variation)
    
    return people_count

def send_detection(people_count: int, confidence: float):
    """
    Send simulated detection to backend API.
    
    Args:
        people_count: Simulated people count
        confidence: Detection confidence score
    """
    try:
        response = requests.post(
            BACKEND_URL,
            params={
                "people_count": people_count,
                "confidence": round(confidence, 2),
                "source": "csv_mock"
            },
            timeout=5
        )
        
        if response.status_code == 200:
            logger.info(f"✓ Mock detection sent: {people_count} people (confidence: {confidence:.2f})")
            return True
        else:
            logger.warning(f"Backend returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        logger.error("✗ Cannot connect to backend. Is FastAPI running on port 8000?")
        return False
    except Exception as e:
        logger.error(f"✗ Error sending detection: {e}")
        return False

def main():
    """Main mock data generation loop"""
    logger.info("Starting mock data generator...")
    logger.info(f"Target backend: {BACKEND_URL}")
    logger.info(f"Interval: {INTERVAL} seconds between detections")
    logger.info("Press Ctrl+C to stop")
    
    connected = False
    
    try:
        while True:
            # Simulate crowd count
            people_count = simulate_crowd_pattern()
            confidence = random.uniform(0.7, 0.95)
            
            # Send to backend
            if send_detection(people_count, confidence):
                connected = True
            elif connected:
                connected = False
                logger.warning("Lost connection to backend")
            
            time.sleep(INTERVAL)
            
    except KeyboardInterrupt:
        logger.info("\nShutting down mock generator...")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
