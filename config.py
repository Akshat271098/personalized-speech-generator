"""Configuration settings for the personalized speech generator."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Ollama Configuration
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama2")

# Audio Configuration
SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", "16000"))
CHANNELS = int(os.getenv("CHANNELS", "1"))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1024"))

# Directory Configuration
BASE_DIR = Path(__file__).parent
USER_PROFILES_DIR = Path(os.getenv("USER_PROFILES_DIR", BASE_DIR / "user_profiles"))
RECORDINGS_DIR = Path(os.getenv("RECORDINGS_DIR", BASE_DIR / "recordings"))

# Create directories if they don't exist
USER_PROFILES_DIR.mkdir(exist_ok=True)
RECORDINGS_DIR.mkdir(exist_ok=True)

# Test Speech Configuration
TEST_SPEECH_DURATION = 1  # minutes
TEST_SPEECH_TOPIC = "abstract concept"
