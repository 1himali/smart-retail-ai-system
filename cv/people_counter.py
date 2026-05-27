"""
Real-time people counter using YOLOv8.
Captures webcam stream and sends detections to FastAPI backend.
"""

import cv2
from ultralytics import YOLO
import requests
import logging
from datetime import datetime
import time
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
BACKEND_URL = "http://localhost:8000/api/detections"
MODEL_PATH = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.5
FRAME_SKIP = 2  # Process every Nth frame for performance

# Load YOLO model
try:
    model = YOLO(MODEL_PATH)
    logger.info(f"✓ YOLO model loaded: {MODEL_PATH}")
except Exception as e:
    logger.error(f"✗ Failed to load YOLO model: {e}")
    sys.exit(1)

# Initialize webcam
try:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam")
    
    # Set camera resolution for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    logger.info("✓ Webcam initialized")
except Exception as e:
    logger.error(f"✗ Webcam initialization failed: {e}")
    logger.info("Falling back to mock data mode...")

def send_detection(people_count: int, confidence: float):
    """
    Send detection to backend API.
    
    Args:
        people_count: Number of people detected
        confidence: Detection confidence score
    """
    try:
        response = requests.post(
            BACKEND_URL,
            params={
                "people_count": people_count,
                "confidence": round(confidence, 2),
                "source": "webcam"
            },
            timeout=5
        )
        
        if response.status_code == 200:
            logger.debug(f"Detection sent: {people_count} people")
            return True
        else:
            logger.warning(f"Backend returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        logger.error("Cannot connect to backend. Is FastAPI running on port 8000?")
        return False
    except Exception as e:
        logger.error(f"Error sending detection: {e}")
        return False

def process_frame(frame):
    """
    Process a single frame and count people.
    
    Args:
        frame: OpenCV frame
        
    Returns:
        (people_count, avg_confidence, annotated_frame)
    """
    try:
        # Run YOLO inference
        results = model(frame, verbose=False)
        
        people_count = 0
        confidences = []
        
        # Count detections with class "person"
        for box in results[0].boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            
            # Filter by confidence threshold and check if class is person (class 0)
            if model.names[class_id] == "person" and confidence >= CONFIDENCE_THRESHOLD:
                people_count += 1
                confidences.append(confidence)
        
        # Calculate average confidence
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0
        
        # Annotate frame with detections
        annotated_frame = results[0].plot()
        
        # Add custom text
        cv2.putText(
            annotated_frame,
            f"People Detected: {people_count}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0, 255, 0),
            2
        )
        
        cv2.putText(
            annotated_frame,
            f"Confidence: {avg_confidence:.2f}",
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )
        
        cv2.putText(
            annotated_frame,
            f"Time: {datetime.now().strftime('%H:%M:%S')}",
            (20, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )
        
        return people_count, avg_confidence, annotated_frame
        
    except Exception as e:
        logger.error(f"Error processing frame: {e}")
        return 0, 0.0, frame

def main():
    """Main detection loop"""
    logger.info("Starting people counter...")
    logger.info(f"Backend URL: {BACKEND_URL}")
    logger.info(f"Confidence threshold: {CONFIDENCE_THRESHOLD}")
    logger.info("Press 'q' to quit")
    
    frame_count = 0
    backend_connected = False
    
    while True:
        try:
            ret, frame = cap.read()
            
            if not ret:
                logger.error("Failed to read from webcam")
                break
            
            frame_count += 1
            
            # Process every Nth frame
            if frame_count % FRAME_SKIP == 0:
                people_count, confidence, annotated_frame = process_frame(frame)
                
                # Send to backend
                if send_detection(people_count, confidence):
                    backend_connected = True
                elif backend_connected:
                    backend_connected = False
                    logger.warning("Lost connection to backend")
            else:
                # Display without processing
                annotated_frame = frame
            
            # Display frame
            cv2.imshow("YOLO People Counter", annotated_frame)
            
            # Exit on 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                logger.info("Shutting down...")
                break
                
        except KeyboardInterrupt:
            logger.info("Interrupted by user")
            break
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            time.sleep(1)
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    logger.info("People counter stopped")

if __name__ == "__main__":
    main()