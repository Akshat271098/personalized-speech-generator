# Personalized Speech Generator

A sophisticated Python application that generates speeches personalized to your unique speaking style, pace, and vocabulary preferences. Unlike traditional speech generators, this system analyzes how you speak and creates content optimized for your natural delivery.

## 🌟 Features

- **Acoustic Voice Analysis**: Deep analysis using librosa for prosodic features:
  - Pitch analysis (mean, range, variability)
  - Speaking rate with actual pause detection
  - Energy and intensity patterns
  - Rhythm and tempo analysis
  - Voice quality indicators
  - Expressiveness classification
- **Text-Based Analysis**: Vocabulary level, sentence structure, formality
- **Personalized Generation**: Creates speeches tailored to your natural speaking patterns
- **Profile Management**: Saves your acoustic profile for quick future generations
- **Flexible Duration**: Generate speeches from 1-60 minutes
- **Local & Private**: Runs entirely on your machine using Ollama
- **Easy to Use**: Simple command-line interface

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start Ollama (in separate terminal)
ollama serve

# 3. Pull required model
ollama pull llama2

# 4. Generate your first speech
python main.py "Your Name" "Your Topic" --duration 5
```

## 📋 Requirements

- Python 3.7+
- Ollama (local LLM server)
- Microphone access
- 10-20 GB disk space (for models)
- librosa and audio analysis dependencies (installed via requirements.txt)

## 🎯 How It Works

### First Time (New User)
1. **Generate Test Speech**: System creates a 1-minute test speech
2. **Record Your Voice**: You read the test speech aloud
3. **Analyze Characteristics**: System analyzes your speaking style:
   - Acoustic features: pitch, pauses, energy, rhythm
   - Text features: vocabulary, sentence structure, formality
4. **Save Profile**: Your complete acoustic and linguistic profile is saved
5. **Generate Personalized Speech**: Create your customized speech

### Subsequent Uses (Existing User)
1. **Load Profile**: System retrieves your saved profile
2. **Generate Speech**: Instantly create personalized content

## 💡 Usage Examples

### Basic Usage
```bash
# Generate a 5-minute speech
python main.py "Alice" "Climate Change" --duration 5

# Generate a 10-minute speech and save to file
python main.py "Alice" "Technology Trends" -d 10 -o speech.txt
```

### Profile Management
```bash
# List all registered users
python main.py --list-users

# View user profile
python main.py "Alice" --show-profile ""

# Force re-analysis of existing user
python main.py "Alice" "New Topic" --reanalyze
```

### Advanced Examples
```bash
# Short 1-minute introduction
python main.py "Bob" "Team Introduction" -d 1

# Long 30-minute lecture
python main.py "Bob" "Machine Learning Fundamentals" -d 30

# Multiple speeches
python main.py "Charlie" "Morning Keynote" -d 15 -o keynote.txt
python main.py "Charlie" "Afternoon Workshop" -d 20 -o workshop.txt
```

## 📁 Project Structure

```
personalized_speech_generator/
├── main.py                 # Main entry point
├── speech_generator.py     # Orchestration logic
├── ollama_client.py        # LLM interface
├── audio_recorder.py       # Audio capture
├── voice_analyzer.py       # Speech analysis
├── user_profile.py         # Profile management
├── config.py              # Configuration
├── requirements.txt       # Dependencies
├── .env.example          # Environment template
├── examples.py           # Usage examples
├── test_setup.py         # Installation tests
├── docs/                 # Documentation
│   ├── ARCHITECTURE.md   # System design
│   ├── CODE_DOCUMENTATION.md  # API reference
│   ├── FLOW_GUIDE.md     # Process flows
│   └── USAGE_GUIDE.md    # Detailed usage
├── user_profiles/        # User data (created automatically)
└── recordings/           # Audio files (created automatically)
```

## ⚙️ Configuration

Create a `.env` file to customize settings:

```bash
# Ollama Configuration
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama2

# Audio Configuration
SAMPLE_RATE=16000
CHANNELS=1
CHUNK_SIZE=1024

# Directory Configuration
USER_PROFILES_DIR=./user_profiles
RECORDINGS_DIR=./recordings
```

## 🔧 Installation

### Prerequisites

#### Install Ollama

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl https://ollama.ai/install.sh | sh
```

**Windows:**
Download from [https://ollama.ai](https://ollama.ai)

#### Install PyAudio

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

### Setup Steps

```bash
# 1. Clone/download the project
cd personalized_speech_generator

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Set up environment (optional)
cp .env.example .env

# 4. Start Ollama server
ollama serve  # Keep this running in separate terminal

# 5. Pull required model
ollama pull llama2

# 6. Verify installation
python test_setup.py
```

## 🧪 Testing

### Run Installation Tests
```bash
python test_setup.py
```

This checks:
- ✅ All dependencies installed
- ✅ Ollama connection working
- ✅ Microphone accessible
- ✅ Speech generation functional

### Run Examples
```bash
# Run all examples
python examples.py all

# Run specific example
python examples.py new        # New user workflow
python examples.py existing   # Existing user workflow
python examples.py profile    # Profile management
python examples.py batch      # Batch generation
```

## 📚 Documentation

- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)**: System design and architecture
- **[CODE_DOCUMENTATION.md](docs/CODE_DOCUMENTATION.md)**: Complete API reference
- **[FLOW_GUIDE.md](docs/FLOW_GUIDE.md)**: Process flows and diagrams
- **[USAGE_GUIDE.md](docs/USAGE_GUIDE.md)**: Comprehensive usage guide

## 🔍 How Speech Personalization Works

The system analyzes multiple characteristics of your speech using advanced acoustic analysis:

### Acoustic Features (librosa-based)
1. **Pitch Analysis**: Mean pitch, pitch range, pitch variability (monotone vs expressive)
2. **Speaking Rate with Pauses**: Actual speaking time vs pauses, pause frequency, speech-to-pause ratio
3. **Energy/Intensity**: Mean energy, dynamic range in decibels
4. **Rhythm & Tempo**: Beat patterns, rhythmic consistency
5. **Voice Quality**: Zero-crossing rate (breathiness), spectral features
6. **Expressiveness**: Vocal variation and emotional range
7. **Speaking Style**: Deliberate, dynamic, expressive, monotone, or balanced

### Text-Based Features
1. **Vocabulary Level**: Basic, intermediate, or advanced based on word complexity
2. **Sentence Structure**: Average sentence length preference
3. **Speech Style**: Formal, casual, or balanced based on word choice
4. **Words Per Minute**: Traditional WPM calculation

### How It Works
All these metrics are extracted from your audio recording and used to generate speeches that match:
- Your natural pitch patterns and expressiveness
- Your preferred pacing and pause patterns
- Your vocabulary sophistication level
- Your sentence complexity preferences
- Your formality level

## ⚡ Performance

- **First-time user**: ~2-5 minutes (includes voice recording and analysis)
- **Existing user**: ~20-60 seconds (LLM generation only)
- **Recording time**: Variable (~60 seconds typical)
- **LLM generation**: 10-30 seconds per speech

## 🔐 Privacy

- **100% Local**: Everything runs on your machine
- **No Cloud**: No data sent to external servers
- **Your Data**: Profiles and recordings stay on your disk
- **Open Source**: Full transparency, inspect the code

## 🐛 Troubleshooting

### Ollama Connection Error
```bash
# Start Ollama server
ollama serve

# Verify it's running
curl http://localhost:11434/api/tags
```

### Microphone Permission Denied
- **macOS**: System Preferences → Security & Privacy → Microphone
- **Linux**: Check PulseAudio/ALSA settings
- **Windows**: Settings → Privacy → Microphone

### Model Not Found
```bash
# Pull the required model
ollama pull llama2

# List available models
ollama list
```

### PyAudio Installation Issues
See [Installation](#installation) section for platform-specific instructions.

## 🎨 Use Cases

- **Business Presentations**: Quarterly reviews, project proposals
- **Educational Lectures**: Course content, tutorials
- **Conference Talks**: Keynotes, technical talks
- **Training Materials**: Workshops, onboarding
- **Creative Content**: Storytelling, creative presentations
- **Academic Presentations**: Research presentations, thesis defense

## 🛠️ Advanced Usage

### Programmatic Access
```python
from speech_generator import SpeechGenerator

generator = SpeechGenerator()
speech = generator.run(
    username="alice",
    topic="Quantum Computing",
    duration_minutes=15,
    force_reanalysis=False
)
print(speech)
```

### Custom Components
```python
from ollama_client import OllamaClient
from voice_analyzer import VoiceAnalyzer

# Direct LLM access
client = OllamaClient()
test_speech = client.generate_test_speech()

# Direct analysis
analyzer = VoiceAnalyzer()
vocab = analyzer.analyze_vocabulary(test_speech)
```

## 📝 TODO / Future Enhancements

- [ ] Integrate real speech-to-text (OpenAI Whisper)
- [ ] Add more acoustic features (jitter, shimmer for voice quality)
- [ ] Emotion recognition from prosody
- [ ] Speaker verification/identification
- [ ] Web interface (Flask/FastAPI)
- [ ] Multi-language support
- [ ] Voice cloning for text-to-speech
- [ ] Cloud storage integration
- [ ] Collaborative speech writing
- [ ] Analytics dashboard
- [ ] Mobile application

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

1. **Speech-to-Text Integration**: Replace placeholder with Whisper
2. **Enhanced Acoustic Analysis**: Add jitter, shimmer, formant analysis
3. **Emotion Detection**: Classify emotional tone from prosody
4. **UI Development**: Web or desktop interface
5. **Testing**: Increase test coverage
6. **Documentation**: More examples and tutorials

## 📄 License

This project is provided as-is for educational and personal use.

## 🙏 Acknowledgments

- **librosa**: Audio analysis framework
- **Ollama**: Local LLM inference

- **Ollama**: For making local LLM deployment easy
- **PyAudio**: For audio capture capabilities
- **LLaMA/Mistral**: For the underlying language models

## 📞 Support

For issues, questions, or suggestions:

1. Check the [Documentation](docs/)
2. Run `python test_setup.py` to diagnose issues
3. Review the [Troubleshooting](#troubleshooting) section
4. Check Ollama documentation: [https://ollama.ai/docs](https://ollama.ai/docs)

## 🎓 Learning Resources

- **Ollama Documentation**: [https://ollama.ai/docs](https://ollama.ai/docs)
- **PyAudio Tutorial**: [https://realpython.com/playing-and-recording-sound-python/](https://realpython.com/playing-and-recording-sound-python/)
- **LLM Basics**: Understanding how language models work

---

**Happy Speech Generating! 🎤✨**

Made with ❤️ for better, more natural presentations.