# 🏷️ Auto-Labeling After Web Scraping

> **Automatically label your underwater objects dataset using AI** - Perfect for training YOLO object detection models without spending hours manually drawing boxes!

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org/)
[![Autodistill](https://img.shields.io/badge/Autodistill-Grounding%20DINO-orange.svg)](https://github.com/autodistill/autodistill)

---

## 📖 Table of Contents
- [What is This?](#-what-is-this)
- [The Problem It Solves](#-the-problem-it-solves)
- [How It Works](#-how-it-works)
- [Quick Start Guide](#-quick-start-guide)
- [What Gets Created](#-what-gets-created)
- [Usage Examples](#-usage-examples)
- [Contributing](#-contributing)
- [Roadmap](#-roadmap)
- [License](#-license)

---

## 🎯 What is This?

This project **automatically labels underwater objects** in images using AI (Grounding DINO), specifically designed for datasets scraped from the web. It's perfect for:

- 🌊 **Underwater object detection** 
- 🤖 **YOLO model training** - Outputs labels in YOLO format
- ⏱️ **Time-saving** - No manual labeling required!
- 🔍 **Visual verification** - Check if labels are correct before training

---

## 💡 The Problem It Solves

### **Before This Tool** 😫
```
You scrape 1000 images from Google → Manual labeling → 10+ hours of work
    ↓
[Draw box] → [Label] → [Save] → [Repeat 1000x] → 😩
```

### **After This Tool** 🎉
```
You scrape 1000 images → Run script → ☕ Coffee break → Done in 10 minutes!
    ↓
AI detects & labels automatically → Quick verification → Train your model! 🚀
```

---

## 🔧 How It Works

```
┌─────────────────────┐
│  Raw Images Folder  │  (Your scraped images)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────┐
│   auto_label.py             │  ← AI Model (Grounding DINO)
│   - Detects objects         │
│   - Creates bounding boxes  │
│   - Generates YOLO labels   │
└──────────┬──────────────────┘
           │
           ▼
┌─────────────────────────────┐
│  Labeled Dataset            │
│  ├── images/                │
│  │   ├── image1.jpg         │
│  │   └── image2.jpg         │
│  └── labels/                │
│      ├── image1.txt         │  ← YOLO format labels
│      └── image2.txt         │
└──────────┬──────────────────┘
           │
           ▼
┌─────────────────────────────┐
│   verify_labels.py          │  ← Visual Verification
│   - Shows boxes on images   │
│   - Helps catch errors      │
└─────────────────────────────┘
```

---

## 🚀 Quick Start Guide

### **Step 1: Install Dependencies**

```bash
pip install opencv-python autodistill autodistill-grounding-dino
```

### **Step 2: Prepare Your Folders**

Create this structure:
```
📁 autolabeling after web scraping/
├── 📄 auto_label.py
├── 📄 verify_labels.py
├── 📄 class.txt
├── 📁 raw_images/          ← Put your scraped images here
└── 📁 labeled_dataset/     ← Labels will be saved here (auto-created)
```

### **Step 3: Configure `auto_label.py`**

Open `auto_label.py` and edit these lines:

```python
# Line 6-7
INPUT_FOLDER = "raw_images"       # Your images folder
OUTPUT_FOLDER = "labeled_dataset" # Where to save results
```

**Optional:** Customize what objects to detect:
```python
# Line 13-24
ontology = CaptionOntology({
    "submarine": "Submarine",
    "naval mine": "Naval_Mine",
    "scuba diver": "Diver",
    "underwater drone": "AUV",
    "torpedo": "Torpedo"
})
```

### **Step 4: Run Auto-Labeling**

```bash
python auto_label.py
```

⏳ **First run takes 2-3 minutes** (downloads AI model)  
⚡ **Subsequent runs are fast!**

### **Step 5: Verify Labels (Recommended)**

Configure `verify_labels.py`:
```python
# Line 7-11
IMG_DIR = "labeled_dataset/images"   # Where your images are
LABEL_DIR = "labeled_dataset/labels" # Where your labels are
CLASSES_FILE = "class.txt"           # Your class names
```

Update `class.txt` with your classes (one per line):
```
Submarine
Naval_Mine
Diver
AUV
Torpedo
```

Run verification:
```bash
python verify_labels.py
```

**Controls:**
- `SPACE` → Next image
- `Q` → Quit

---

## 📦 What Gets Created

### **File Structure**
```
📁 labeled_dataset/
├── 📁 images/
│   ├── submarine_001.jpg
│   ├── mine_002.jpg
│   └── diver_003.jpg
└── 📁 labels/
    ├── submarine_001.txt    ← YOLO format
    ├── mine_002.txt
    └── diver_003.txt
```

### **Label Format (YOLO)**
Each `.txt` file contains:
```
class_id x_center y_center width height
```

**Example (`submarine_001.txt`):**
```
0 0.52 0.33 0.15 0.22
1 0.78 0.65 0.08 0.12
```

Where:
- `0` = Class ID (0=Submarine, 1=Naval_Mine, etc.)
- `0.52` = X-coordinate of center (normalized 0-1)
- `0.33` = Y-coordinate of center (normalized 0-1)
- `0.15` = Box width (normalized)
- `0.22` = Box height (normalized)

## 🎨 Screenshots

### **Verification Tool in Action**

```
┌────────────────────────────────────────┐
│  Label Verification         [800x600]  │
├────────────────────────────────────────┤
│                                        │
│    🟢 Submarine                        │
│    ┌──────────────┐                   │
│    │              │                   │
│    │    [Photo]   │    🟢 Diver       │
│    │              │     ┌────┐        │
│    └──────────────┘     └────┘        │
│                                        │
│  Press SPACE for next, Q to quit      │
└────────────────────────────────────────┘
```

---

## 🤝 Contributing

We'd love your help to make this better! Here are ways to contribute:

### **🌟 Priority Improvements**

1. **Add More Classes**
   - Extend the ontology with more underwater objects
   - Add surface vessels, marine life, etc.

2. **Improve Accuracy**
   - Fine-tune detection confidence thresholds
   - Add better synonyms for existing classes

3. **Better Visualization**
   - Add confidence scores to boxes
   - Color-code different classes
   - Add statistics (detections per image)

4. **Batch Processing**
   - Add progress bars
   - Multi-threading support
   - Resume interrupted labeling

5. **Export Formats**
   - Add COCO JSON export
   - Add Pascal VOC XML export
   - Add labelImg format

6. **GUI Interface**
   - Simple drag-and-drop interface
   - Real-time preview
   - Edit labels visually

### **How to Contribute**

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### **Coding Standards**

- Use clear variable names
- Add comments for complex logic
- Follow PEP 8 style guide
- Test with sample images before submitting

---

### **System Requirements**
- Python 3.8+
- 4GB RAM minimum (8GB recommended)
- GPU recommended but not required
- Windows/Linux/Mac compatible

---

## ⚠️ Known Limitations

1. **Accuracy depends on image quality** - Blurry/dark images may fail
2. **First run is slow** - Downloads 1.7GB model
3. **May miss small objects** - Works best with clear, large objects
4. **False positives possible** - Always verify before training

---

## 📧 Support

Got questions? Found a bug?

- 🐛 **Open an issue** on GitHub
- 💬 **Discussions** tab for general questions
- 📖 **Check the code comments** for implementation details

---

## 📄 License

This project is open-source and available under the MIT License.

---