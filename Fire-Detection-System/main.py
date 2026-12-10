import cv2
from pathlib import Path
from fire_detector import FireDetection

print("\n===== FIRE DETECTION SYSTEM =====")
print("0. Live Camera")
print("1. Video File")

choice = input("\nChoose input source (0/1): ").strip()

if choice == "0":
    cap = cv2.VideoCapture(0)

elif choice == "1":
    video_path = Path(__file__).resolve().parent / "assets" / "fire_video.mp4"
    cap = cv2.VideoCapture(str(video_path))

else:
    print("Invalid choice!")
    exit()

if not cap.isOpened():
    print("Error: Could not open input source.")
    exit()

fire_detector = FireDetection()

try:
    while True:
        success, frame = cap.read()

        if not success:
            break

        fire_frame = fire_detector.detectFire(frame)

        cv2.imshow("Fire Detection System", fire_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()