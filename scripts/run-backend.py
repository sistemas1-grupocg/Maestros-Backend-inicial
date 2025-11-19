import subprocess
import sys
import os

def run_backend():
    """Run the FastAPI backend server"""
    # Change to backend directory
    backend_dir = os.path.join(os.getcwd(), "backend")
    
    print("Installing Python dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "./requirements.txt"], check=True)
    
    print("\nSeeding database with sample data...")
    subprocess.run([sys.executable, "-m", "seed"], check=True)
    
    print("\nStarting FastAPI server on http://localhost:8000")
    print("API documentation available at http://localhost:8000/docs")
    subprocess.run([
        sys.executable, "-m", "uvicorn", 
        "main:app", 
        "--reload", 
        "--host", "0.0.0.0",
        "--port", "8000"
    ])

if __name__ == "__main__":
    run_backend()
