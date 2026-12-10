"""Runs the whole pipeline (scripts 01 to 06) in order."""
import subprocess
import sys

scripts = [
    "01_understanding.py",
    "02_cleaning.py",
    "03_eda.py",
    "04_visualization.py",
    "05_model_training.py",
    "06_test_prediction.py",
]

for script in scripts:
    print("\n" + "=" * 60)
    print("RUNNING", script)
    print("=" * 60)
    result = subprocess.run([sys.executable, script])
    if result.returncode != 0:
        print(f"\n{script} failed. Fix the error above and run again.")
        sys.exit(result.returncode)

print("\nAll steps finished.")
print("Start the dashboard with:  python -m streamlit run app.py")
