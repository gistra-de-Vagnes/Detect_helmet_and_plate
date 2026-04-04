# Helmet & License Plate Detection GUI

This project provides a simple graphical user interface (GUI) for detecting helmets and license plates in images, videos, and live camera streams using two YOLO models.

## Features
- Load and process images for helmet and license plate detection
- Load and process videos for helmet and license plate detection
- Open and process live camera feed for helmet and license plate detection
- Visualize detection results with bounding boxes and confidence scores

## Requirements
- Python 3.8+
- [Ultralytics YOLO](https://docs.ultralytics.com/) (`pip install ultralytics`)
- OpenCV (`pip install opencv-python`)
- Pillow (`pip install pillow`)
- Tkinter (usually included with Python)

## Setup
1. Clone or download this repository.
2. Place your YOLO models (`helmet_best.pt` and `lp_best.pt`) in the project directory.
3. Install dependencies:
   ```bash
   pip install ultralytics opencv-python pillow
   ```

## Usage
1. Run the application:
   ```bash
   python main.py
   ```
2. Use the GUI buttons to:
   - Load an image
   - Load a video
   - Open the camera
3. The application will display detection results for both helmets and license plates.

## File Structure
- `main.py`: Main application code and GUI
- `helmet_best.pt`: YOLO model for helmet detection
- `lp_best.pt`: YOLO model for license plate detection

## Notes
- Make sure your models are compatible with Ultralytics YOLO.
- Detection results are shown with green boxes for helmets and blue boxes for license plates.

## License
This project is for educational and research purposes.
