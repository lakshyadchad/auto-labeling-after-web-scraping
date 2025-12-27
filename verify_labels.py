import cv2
import os

# --- CONFIGURATION (EDIT THIS SECTION) ---
# 1. Where are your images?
IMG_DIR = "" 
# 2. Where are your matching text labels?
LABEL_DIR = ""
# 3. Where is your list of class names?
CLASSES_FILE = "" 

def visualize_dataset():
    # --- STEP 1: LOAD CLASS NAMES ---
    # We need to know that "0" means "Submarine" and "1" means "Mine"
    # If the file doesn't exist, we create a temporary list
    if os.path.exists(CLASSES_FILE):
        with open(CLASSES_FILE, 'r') as f:
            classes = f.read().strip().split('\n')
    else:
        classes = ["Submarine", "Naval_Mine", "Diver", "AUV" , "Torpedo"]
        print("Warning: classes.txt not found. Using default list.")

    # --- STEP 2: GET FILE LIST ---
    # We look for all .jpg or .png files in the image directory
    image_files = [f for f in os.listdir(IMG_DIR) if f.endswith(('.jpg', '.png', '.jpeg'))]
    
    if not image_files:
        print(f"❌ Error: No images found in {IMG_DIR}")
        return

    print(f"Found {len(image_files)} images. Starting visual check...")
    print("Controls: Press 'SPACE' for next image. Press 'Q' to quit.")

    # --- STEP 3: LOOP THROUGH IMAGES ---
    for img_file in image_files:
        # Construct full path to the image
        img_path = os.path.join(IMG_DIR, img_file)
        
        # Read the image using OpenCV
        img = cv2.imread(img_path)
        if img is None:
            continue
            
        # Get dimensions (Height, Width) - Essential for un-normalizing
        h, w, _ = img.shape

        # Construct the expected label filename
        # If image is 'ship.jpg', label must be 'ship.txt'
        label_file = os.path.splitext(img_file)[0] + ".txt"
        label_path = os.path.join(LABEL_DIR, label_file)

        # --- STEP 4: PROCESS LABELS ---
        if os.path.exists(label_path):
            with open(label_path, 'r') as f:
                lines = f.readlines()

            for line in lines:
                # Parse the YOLO line: "0 0.52 0.33 0.1 0.2"
                parts = line.strip().split()
                
                # Extract values
                class_id = int(parts[0])
                x_center_norm = float(parts[1])
                y_center_norm = float(parts[2])
                width_norm = float(parts[3])
                height_norm = float(parts[4])

                # --- THE MATH (Un-Normalizing) ---
                # Convert 0-1 range back to actual pixels
                # x_center in pixels
                x_c = int(x_center_norm * w)
                y_c = int(y_center_norm * h)
                # Box width/height in pixels
                box_w = int(width_norm * w)
                box_h = int(height_norm * h)

                # Calculate Top-Left Corner (x1, y1) and Bottom-Right Corner (x2, y2)
                x1 = int(x_c - (box_w / 2))
                y1 = int(y_c - (box_h / 2))
                x2 = int(x_c + (box_w / 2))
                y2 = int(y_c + (box_h / 2))

                # --- STEP 5: DRAW ---
                # Draw the rectangle (Green color, thickness 2)
                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                # Get the class name text
                class_name = classes[class_id] if class_id < len(classes) else str(class_id)
                
                # Draw a little text background so it's readable
                cv2.rectangle(img, (x1, y1 - 20), (x1 + 100, y1), (0, 255, 0), -1)
                # Put the text (White color)
                cv2.putText(img, class_name, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)

        else:
            # If no label file exists, just write "No Label" on the image
            cv2.putText(img, "NO LABEL FOUND", (30, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # --- STEP 6: DISPLAY ---
        # Resize window so huge images don't fill your screen
        cv2.namedWindow("Label Verification", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Label Verification", 800, 600)
        
        cv2.imshow("Label Verification", img)

        # Wait for key press
        key = cv2.waitKey(0)
        
        # logic to quit
        if key == ord('q'):
            print("Exiting...")
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    visualize_dataset()