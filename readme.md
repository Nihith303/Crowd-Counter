# Human Detection Walkthrough

## Prerequisities
- Python 3.11.xx
- Webcam connected.

## Steps to Run
1.  **Install Dependencies** (if not already done):
    ```bash
    py -3.11 -m venv .IBM
    .IBM\Scripts\activate
    pip install -r requirements.txt
    ```
2.  **Run the Script**:
    ```bash
    python app.py
    ```

## Verification
-   **Window Opens**: You should see a window titled "Human Detection & Crowd Counting".
-   **Detection**: It will download `yolov8n.pt` on the first run. Once loaded, it should detect people.
-   **Tracking**: Each person should have a unique ID number.
-   **Counters**: The text at the top left shows the count of people in the current frame.
-   **Exit**: Press `q` to close the application.

## Troubleshooting
-   **"Could not open webcam"**: Check if another app is using the camera. Try changing `cv2.VideoCapture(0)` to `1` in [main.py](file:///d:/Human%20Detection/main.py).
-   **Slow Performance**: On older CPUs, it might be slow. The script uses `yolov8n` (nano) which is the fastest model.
