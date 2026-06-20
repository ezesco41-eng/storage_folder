# ==========================================
# FILE LOCATION: runner_folder/Pypi.py
# ==========================================
import sys

# Append the relative structural path to the system execution stack
sys.path.append('../storage_folder')

# Safe verification import
import storage_folder

if __name__ == "__main__":
    print("--- CROSS-FOLDER ROUTING VERIFICATION ---")
    
    # Validation Pipeline
    print(f"Test A (>): {storage_folder.calculate_values(10, 2)}")
    print(f"Test B (<): {storage_folder.calculate_values(2, 3)}")
    print(f"Test C (=): {storage_folder.calculate_values(5, 5)}")