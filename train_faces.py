# ==============================================
# TRAIN FACES SCRIPT
# Creates face encodings from student photos
# ==============================================

import os
import cv2
import pickle
from datetime import datetime

print("🤖 FACE RECOGNITION TRAINING")
print("=" * 50)

# Check if known_faces folder exists
faces_dir = "data/known_faces"
if not os.path.exists(faces_dir):
    print(f"❌ Folder not found: {faces_dir}")
    print(f"Please create folder and add student photos.")
    print(f"Format: Name_ID.jpg (e.g., Rahul_2023001.jpg)")
    exit()

# Get all image files
image_files = [f for f in os.listdir(faces_dir) 
               if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

if len(image_files) == 0:
    print(f"❌ No images found in: {faces_dir}")
    print(f"\nPlease add student photos with naming format:")
    print(f"  • Rahul_2023001.jpg")
    print(f"  • Priya_2023002.jpg")
    print(f"  • Amit_2023003.jpg")
    exit()

print(f"📸 Found {len(image_files)} student photos")
print("\nProcessing images...")

# Initialize face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

trained_data = []
success_count = 0

for i, image_file in enumerate(image_files, 1):
    try:
        # Load image
        image_path = os.path.join(faces_dir, image_file)
        image = cv2.imread(image_path)
        
        if image is None:
            print(f"  {i}. ❌ Cannot read: {image_file}")
            continue
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray, 
            scaleFactor=1.1, 
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        if len(faces) > 0:
            # Extract name from filename
            name = os.path.splitext(image_file)[0]
            
            # Get first face
            x, y, w, h = faces[0]
            
            # Save face region
            face_region = image[y:y+h, x:x+w]
            
            # Save face image for verification
            face_filename = f"data/encodings/face_{name}.jpg"
            cv2.imwrite(face_filename, face_region)
            
            trained_data.append({
                "filename": image_file,
                "name": name,
                "face_count": len(faces),
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            
            success_count += 1
            print(f"  {i}. ✓ {name} - Face detected")
        else:
            print(f"  {i}. ⚠️ No face found in: {image_file}")
            
    except Exception as e:
        print(f"  {i}. ❌ Error processing {image_file}: {str(e)}")

# Save training data
if success_count > 0:
    training_file = "data/encodings/training_data.pkl"
    
    with open(training_file, "wb") as f:
        pickle.dump(trained_data, f)
    
    print("\n" + "=" * 50)
    print("✅ TRAINING COMPLETE!")
    print("=" * 50)
    print(f"\n📊 RESULTS:")
    print(f"  • Total images processed: {len(image_files)}")
    print(f"  • Faces successfully detected: {success_count}")
    print(f"  • Training data saved to: {training_file}")
    
    print(f"\n📁 VERIFICATION:")
    print(f"  Check 'data/encodings/' folder for extracted face images")
    
    print(f"\n🎯 NEXT STEP:")
    print(f"  Run: python take_attendance.py")
    
else:
    print("\n❌ TRAINING FAILED!")
    print("No faces were detected in any image.")
    print("\n💡 TIPS:")
    print("  • Use clear frontal face photos")
    print("  • Good lighting is important")
    print("  • Remove sunglasses/hats")
    print("  • Face should cover most of the image")

print("\n" + "=" * 50)
