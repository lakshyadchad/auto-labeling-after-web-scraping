import os
from autodistill_grounding_dino import GroundingDINO
from autodistill.detection import CaptionOntology

# --- CONFIGURATION ---
INPUT_FOLDER = ""  # Where your raw images are
OUTPUT_FOLDER = "" # Where the results will go

# 1. Define the Ontology (The "Dictionary")
# Left side: What you type (Natural Language Prompt for the AI)
# Right side: What the label will be saved as (Class Name)
ontology = CaptionOntology({

    # for example

    "submarine": "Submarine",
    "naval mine": "Naval_Mine",
    "underwater mine": "Naval_Mine", # Synonyms help capture more variations
    "scuba diver": "Diver",
    "frogman": "Diver",
    "underwater drone": "AUV",
    "autonomous underwater vehicle": "AUV",
    "Torpedo Shape": "Torpedo Shape"
})

def auto_label_images():
    print("Loading Grounding DINO (This might take a minute)...")
    base_model = GroundingDINO(ontology=ontology)
    
    # Check if INPUT_FOLDER has subdirectories or images directly
    items = os.listdir(INPUT_FOLDER)
    subdirs = [item for item in items if os.path.isdir(os.path.join(INPUT_FOLDER, item))]
    images = [item for item in items if item.lower().endswith(('.jpg', '.jpeg', '.png', '.webp', '.ashx'))]
    
    if subdirs and not images:
        # Images are in subdirectories - process each subdirectory
        print(f"Found {len(subdirs)} subdirectories in '{INPUT_FOLDER}'")
        for subdir in subdirs:
            subdir_path = os.path.join(INPUT_FOLDER, subdir)
            output_subdir = os.path.join(OUTPUT_FOLDER, subdir)
            
            print(f"\nProcessing '{subdir}'...")
            try:
                base_model.label(
                    input_folder=subdir_path,
                    output_folder=output_subdir
                )
                print(f"✓ Completed '{subdir}'")
            except Exception as e:
                print(f"✗ Error processing '{subdir}': {e}")
    else:
        # Images are directly in INPUT_FOLDER
        print(f"Auto-labeling images in '{INPUT_FOLDER}'...")
        base_model.label(
            input_folder=INPUT_FOLDER,
            output_folder=OUTPUT_FOLDER
        )
    
    print(f"\nDone! Labeled dataset saved to '{OUTPUT_FOLDER}'")

if __name__ == "__main__":
    # Create input folder if it doesn't exist to prevent errors
    if not os.path.exists(INPUT_FOLDER):
        os.makedirs(INPUT_FOLDER)
        print(f"Created '{INPUT_FOLDER}'. Please put your clear images inside it and run again.")
    else:
        auto_label_images()