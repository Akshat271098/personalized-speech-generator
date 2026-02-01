# Personalized Speech Generator - Usage Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Basic Usage](#basic-usage)
4. [Advanced Features](#advanced-features)
5. [Configuration](#configuration)
6. [Troubleshooting](#troubleshooting)
7. [Examples](#examples)
8. [Tips & Best Practices](#tips--best-practices)
9. [FAQ](#faq)

---

## Quick Start

### 5-Minute Setup

```bash
# 1. Navigate to project directory
cd personalized_speech_generator

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment (optional)
cp .env.example .env

# 4. Ensure Ollama is running
ollama serve

# 5. Generate your first speech!
python main.py "Your Name" "Your Topic" --duration 5
```

---

## Installation

### Prerequisites

Before you begin, ensure you have:
- **Python 3.7 or higher**
- **Ollama** installed and running
- **Microphone** access on your system
- **10-20 GB** free disk space (for Ollama models)

### Step 1: Install Ollama

#### macOS
```bash
# Download and install from https://ollama.ai
# Or use Homebrew
brew install ollama
```

#### Linux
```bash
curl https://ollama.ai/install.sh | sh
```

#### Windows
Download installer from [https://ollama.ai](https://ollama.ai)

### Step 2: Start Ollama and Pull Model

```bash
# Start Ollama server (in a separate terminal)
ollama serve

# Pull the default model (llama2)
ollama pull llama2

# Verify it's working
ollama list
```

Expected output:
```
NAME                    ID              SIZE      MODIFIED
llama2:latest           78e26419b446    3.8 GB    2 minutes ago
```

### Step 3: Install Python Dependencies

```bash
# Clone/download the project
cd personalized_speech_generator

# Install requirements
pip install -r requirements.txt
```

#### Troubleshooting PyAudio Installation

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

**Linux (Fedora):**
```bash
sudo dnf install portaudio-devel
pip install pyaudio
```

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

### Step 4: Configure Environment (Optional)

```bash
# Copy example configuration
cp .env.example .env

# Edit with your preferences
nano .env
```

### Step 5: Verify Installation

```bash
# Test the installation
python -c "import ollama; import pyaudio; import wave; print('✅ All dependencies installed!')"
```

---

## Basic Usage

### Command Structure

```bash
python main.py <USERNAME> <TOPIC> [OPTIONS]
```

### Required Arguments

- `USERNAME`: Your name (used to store/retrieve your speech profile)
- `TOPIC`: The topic for your speech

### Optional Arguments

- `--duration, -d`: Speech duration in minutes (default: 5, range: 1-60)
- `--reanalyze, -r`: Force re-analysis even if profile exists
- `--list-users, -l`: List all registered users
- `--show-profile, -s`: Display profile for specified user
- `--output, -o`: Save speech to a file

---

## Your First Speech Generation

### Step-by-Step Walkthrough

#### 1. Run the Command
```bash
python main.py "Alice Johnson" "Climate Change" --duration 5
```

#### 2. System Checks for Profile
```
🆕 Processing new user: Alice Johnson
==================================================
```

Since this is your first time, the system will analyze your speaking style.

#### 3. Read the Test Speech

The system generates and displays a test speech:
```
============================================================
Please read the following speech aloud:
============================================================

In the realm of consciousness, time flows like a river,
carrying moments both fleeting and eternal. We perceive
reality through subjective lenses, filtering experiences
through memories and expectations...

[continues for ~150 words]

============================================================
Press Enter when you're ready to start recording...
```

**Action Required**: 
- Read the text silently to familiarize yourself
- Press Enter when ready

#### 4. Record Your Speech

```
🎤 Recording started... Press Enter when done speaking.
```

**Action Required**:
- Read the test speech aloud clearly
- Speak at your natural pace
- Press Enter when finished

```
⏹️  Recording stopped.
💾 Recording saved to: recordings/alice_johnson_test_recording.wav
```

#### 5. Analysis in Progress

```
🔍 Analyzing speech characteristics...
   Transcribing audio... (simulated)
   Computing speech metrics...
   Running LLM-based analysis...
✅ Analysis complete!
```

#### 6. View Your Profile

```
User Profile: alice_johnson
==================================================
Last Updated: 2026-02-02T10:30:00
Speaking Rate: 165 words/minute
Vocabulary Level: intermediate
Average Sentence Length: 14.3 words
Speech Style: balanced
Pronunciation: good
Fluency: fluent
==================================================
```

#### 7. Receive Your Personalized Speech

```
📄 YOUR PERSONALIZED SPEECH
==================================================

Climate change stands as one of the defining challenges 
of our generation. As we witness rising temperatures and 
shifting weather patterns, it becomes clear that action 
is needed now...

[personalized 5-minute speech continues]

==================================================
```

**Success!** Your profile is now saved. Next time will be much faster!

---

## Advanced Features

### Profile Management

#### List All Users
```bash
python main.py --list-users
```

Output:
```
📋 Registered Users:
========================================
  • alice_johnson
  • bob_smith
  • charlie_davis
========================================
```

#### View User Profile
```bash
python main.py "Alice Johnson" --show-profile ""
```

**Note**: Topic argument is required but not used, so pass an empty string.

#### Force Profile Re-analysis
```bash
python main.py "Alice Johnson" "New Topic" --reanalyze
```

Use this when:
- Your speaking style has changed
- Previous analysis was poor quality
- You want to update your profile

### Saving Speeches to Files

#### Save to Specific File
```bash
python main.py "Alice" "Education" -d 10 -o speeches/education_speech.txt
```

Output:
```
💾 Speech saved to: speeches/education_speech.txt
```

#### Auto-generated Filename
```bash
python main.py "Alice" "Technology" -d 5 -o my_speeches/
```

This creates: `my_speeches/Technology_YYYYMMDD_HHMMSS.txt`

### Custom Duration

#### Short Speech (1 minute)
```bash
python main.py "Alice" "Quick Intro" --duration 1
```
Generates ~150-180 words

#### Long Speech (30 minutes)
```bash
python main.py "Alice" "Comprehensive Analysis" --duration 30
```
Generates ~4500-5400 words

### Different Speech Topics

#### Professional Topics
```bash
python main.py "Alice" "Quarterly Business Review" -d 10
python main.py "Alice" "Project Proposal: AI Implementation" -d 15
python main.py "Alice" "Team Leadership Best Practices" -d 7
```

#### Educational Topics
```bash
python main.py "Alice" "Introduction to Machine Learning" -d 20
python main.py "Alice" "History of Ancient Rome" -d 12
python main.py "Alice" "Mathematical Proof: Pythagorean Theorem" -d 5
```

#### Creative Topics
```bash
python main.py "Alice" "The Future of Space Exploration" -d 8
python main.py "Alice" "Art and Technology: A Modern Synthesis" -d 6
python main.py "Alice" "Storytelling in the Digital Age" -d 10
```

---

## Configuration

### Environment Variables

Edit `.env` file to customize behavior:

```bash
# Ollama Configuration
OLLAMA_HOST=http://localhost:11434    # Ollama server URL
OLLAMA_MODEL=llama2                   # LLM model to use

# Audio Configuration
SAMPLE_RATE=16000                     # Audio sample rate (Hz)
CHANNELS=1                            # Audio channels (1=mono, 2=stereo)
CHUNK_SIZE=1024                       # Audio buffer size

# Directory Configuration
USER_PROFILES_DIR=./user_profiles     # Where to store profiles
RECORDINGS_DIR=./recordings           # Where to save recordings
```

### Using Different LLM Models

#### List Available Models
```bash
ollama list
```

#### Pull a Different Model
```bash
# Smaller, faster model
ollama pull mistral

# Larger, more capable model
ollama pull llama2:70b

# Code-specialized model
ollama pull codellama
```

#### Configure Model in .env
```bash
# Edit .env file
OLLAMA_MODEL=mistral
```

Or override for single run:
```bash
OLLAMA_MODEL=mistral python main.py "Alice" "Tech Talk" -d 5
```

### Audio Quality Settings

#### Higher Quality (Better, Larger Files)
```bash
# .env file
SAMPLE_RATE=44100
CHANNELS=2
```

#### Lower Quality (Faster, Smaller Files)
```bash
# .env file
SAMPLE_RATE=8000
CHANNELS=1
```

---

## Troubleshooting

### Common Issues

#### Issue: "Cannot connect to Ollama"

**Error Message:**
```
❌ Error: Connection refused to http://localhost:11434
```

**Solution:**
```bash
# Start Ollama server
ollama serve

# In another terminal, try again
python main.py "Alice" "Topic" -d 5
```

**Alternative Solution:**
Check if Ollama is running on a different port:
```bash
# Check Ollama status
ps aux | grep ollama

# Set custom host in .env
OLLAMA_HOST=http://localhost:12345
```

---

#### Issue: "Microphone permission denied"

**Error Message:**
```
❌ Error: [Errno -9997] Invalid sample rate
```

**macOS Solution:**
1. Open System Preferences
2. Go to Security & Privacy → Privacy → Microphone
3. Enable access for Terminal/Python

**Linux Solution:**
```bash
# Check microphone devices
arecord -l

# Test microphone
arecord -d 5 test.wav
aplay test.wav
```

**Windows Solution:**
1. Settings → Privacy → Microphone
2. Enable microphone access for apps
3. Restart terminal

---

#### Issue: "No module named 'pyaudio'"

**Error Message:**
```
ModuleNotFoundError: No module named 'pyaudio'
```

**Solution:**
See [PyAudio Installation](#troubleshooting-pyaudio-installation) section above.

---

#### Issue: "Model not found"

**Error Message:**
```
❌ Error: Model 'llama2' not found
```

**Solution:**
```bash
# Pull the model
ollama pull llama2

# Or use a different model
ollama pull mistral
```

---

#### Issue: Recording is silent

**Symptoms:**
- Recording completes but audio analysis shows 0 words
- Speech generation uses default profile

**Solution:**
```bash
# Test your microphone
python -c "
import pyaudio
p = pyaudio.PyAudio()
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        print(f'{i}: {info[\"name\"]}')
"

# Select correct device in config.py (advanced)
```

---

#### Issue: Speech generation is too slow

**Symptoms:**
- Ollama takes 1+ minute to generate speech
- System appears frozen

**Solutions:**

1. **Use smaller model:**
```bash
ollama pull mistral  # Faster than llama2
```

2. **Reduce duration:**
```bash
python main.py "Alice" "Topic" -d 3  # Instead of 10
```

3. **Check system resources:**
```bash
# Monitor CPU/RAM usage
top  # or htop on Linux

# Ensure Ollama has resources
```

4. **Use GPU acceleration (if available):**
Ollama automatically uses GPU when available. Verify:
```bash
nvidia-smi  # For NVIDIA GPUs
```

---

## Examples

### Example 1: Professional Presentation

**Scenario**: You need a 10-minute presentation for a business meeting.

```bash
# First time (with voice analysis)
python main.py "Sarah Chen" "Q4 Sales Review" --duration 10 --output presentations/q4_sales.txt

# The system will:
# 1. Analyze your speaking style (2 minutes)
# 2. Generate tailored 10-min speech (30 seconds)
# 3. Save to presentations/q4_sales.txt
```

**Expected Output File:**
```
Personalized Speech for Sarah Chen
Topic: Q4 Sales Review
Duration: 10 minutes
============================================================

[Opening that matches Sarah's speaking pace]
Good morning everyone. Today, we're going to review our 
fourth quarter sales performance...

[Continues for ~1650 words based on Sarah's 165 WPM pace]
```

---

### Example 2: Educational Lecture

**Scenario**: Creating a 20-minute lecture for students.

```bash
python main.py "Dr. Martinez" "Introduction to Quantum Mechanics" -d 20
```

**Process:**
1. System loads Dr. Martinez's existing profile
2. Generates 20-minute lecture (~3000 words)
3. Matches vocabulary to their "advanced" level
4. Uses their formal speech style

---

### Example 3: Multiple Speeches Same Day

**Scenario**: Need several speeches for different events.

```bash
# Morning: Conference keynote
python main.py "Alex" "The Future of AI" -d 15 -o speeches/morning_keynote.txt

# Afternoon: Workshop introduction
python main.py "Alex" "Hands-on Machine Learning" -d 5 -o speeches/workshop_intro.txt

# Evening: Award ceremony
python main.py "Alex" "Celebrating Innovation" -d 3 -o speeches/awards_ceremony.txt
```

All speeches will match Alex's natural speaking style!

---

### Example 4: Team Members Sharing Profile

**Scenario**: Multiple team members using the system.

```bash
# Alice creates her profile
python main.py "Alice" "Team Updates" -d 5

# Bob creates his profile
python main.py "Bob" "Technical Deep-Dive" -d 10

# Charlie creates their profile
python main.py "Charlie" "Project Roadmap" -d 7

# List all team members
python main.py --list-users

# View individual profiles
python main.py "Alice" --show-profile ""
python main.py "Bob" --show-profile ""
```

---

### Example 5: Updating Your Profile

**Scenario**: Your speaking style has changed over time.

```bash
# Check current profile
python main.py "Jordan" --show-profile ""

# Output shows old metrics:
# Speaking Rate: 140 words/minute
# Vocabulary Level: basic

# Force re-analysis
python main.py "Jordan" "New Topic" -d 5 --reanalyze

# New profile will be created and old one saved to history
```

---

## Tips & Best Practices

### Recording Best Practices

#### Environment Setup
- **Quiet room**: Minimize background noise
- **Microphone position**: 6-12 inches from mouth
- **Consistent posture**: Sit or stand comfortably
- **Volume check**: Speak at normal presentation volume

#### Reading the Test Speech
- **Natural pace**: Don't rush or slow down artificially
- **Clear pronunciation**: Enunciate as you normally would
- **Comfortable breathing**: Pause naturally between sentences
- **No interruptions**: Complete the entire reading

#### Common Mistakes to Avoid
❌ Reading too fast to "get it over with"
❌ Using an unnatural "presentation voice"
❌ Stopping and restarting multiple times
❌ Reading in a noisy environment

✅ Read as if presenting to a real audience
✅ Use your natural speaking rhythm
✅ Take natural pauses
✅ Ensure quiet recording environment

---

### Profile Management Tips

#### When to Create a New Profile
- First time using the system
- Significant change in speaking style
- Different language/accent
- Different context (formal vs. casual)

#### When to Reuse Existing Profile
- Same speaking context
- Within a few months of creation
- Same language/style
- Profile metrics still feel accurate

#### Profile History
The system automatically saves profile history:
```json
{
  "username": "alice",
  "current_metrics": {...},
  "history": [
    {"timestamp": "2026-01-15", "metrics": {...}},
    {"timestamp": "2025-12-20", "metrics": {...}}
  ]
}
```

---

### Speech Topic Tips

#### Be Specific
❌ "Talk about technology"
✅ "The impact of AI on healthcare diagnostics"

❌ "Environment"
✅ "Practical steps for reducing plastic waste in urban areas"

#### Consider Your Audience
- Technical audience: Use specific terminology
- General audience: Broad, accessible topics
- Mixed audience: Balance technical and accessible

#### Topic Examples by Duration

**1-3 minutes (Elevator pitch):**
- Product introduction
- Quick update
- Brief argument
- Simple explanation

**5-7 minutes (Standard presentation):**
- Project overview
- Concept explanation
- Case study
- Opinion piece

**10-15 minutes (Detailed presentation):**
- Comprehensive analysis
- Training module
- Detailed proposal
- In-depth tutorial

**20-30 minutes (Lecture/Keynote):**
- Full lecture
- Keynote address
- Workshop content
- Comprehensive training

---

### Optimization Tips

#### Faster Generation
```bash
# Use smaller models
OLLAMA_MODEL=mistral python main.py "User" "Topic" -d 5

# Request shorter speeches
python main.py "User" "Topic" -d 3  # Instead of -d 10

# Disable LLM analysis for profile creation (in code)
use_llm_analysis=False
```

#### Better Quality
```bash
# Use larger models
OLLAMA_MODEL=llama2:70b python main.py "User" "Topic" -d 10

# Provide detailed topics
python main.py "User" "Detailed description of topic with context" -d 10
```

#### Batch Processing
```bash
# Create a script for multiple speeches
for topic in "Topic1" "Topic2" "Topic3"; do
    python main.py "User" "$topic" -d 5 -o "speeches/${topic}.txt"
done
```

---

## FAQ

### General Questions

**Q: Do I need to record every time?**
A: No! Only the first time for each user, or when using `--reanalyze`.

**Q: How accurate is the speech personalization?**
A: The system matches your speaking pace, vocabulary level, and style. Accuracy improves with good quality recording.

**Q: Can I use this offline?**
A: Yes! Once Ollama and models are installed, everything runs locally.

**Q: How much disk space do I need?**
A: Approximately 10-20 GB for Ollama and models, plus minimal space for profiles and recordings.

---

### Technical Questions

**Q: What models work best?**
A: 
- **llama2**: Best balance of speed and quality
- **mistral**: Faster, still good quality
- **llama2:70b**: Best quality, but slow (needs powerful hardware)

**Q: Can I use other LLM providers?**
A: Currently designed for Ollama. Adapting to OpenAI/Anthropic would require code modifications.

**Q: Is my data private?**
A: Yes! Everything runs locally. No data sent to external servers.

**Q: Can I delete my profile?**
A: Yes, manually delete the JSON file:
```bash
rm user_profiles/username.json
```

---

### Usage Questions

**Q: What's the recommended duration for a beginner?**
A: Start with 3-5 minutes. It's manageable and generates quickly.

**Q: Can I edit the generated speech?**
A: Yes! Save it to a file with `-o` and edit as needed:
```bash
python main.py "User" "Topic" -d 5 -o speech.txt
# Then edit speech.txt with any text editor
```

**Q: Does it work for different languages?**
A: The system is designed for English. Other languages may work but aren't optimized. Use a model trained on your target language.

**Q: Can multiple people share one computer?**
A: Yes! Each user has their own profile identified by username.

---

### Troubleshooting Questions

**Q: Why is my profile showing incorrect metrics?**
A: 
- Recording quality was poor
- Background noise affected analysis
- Recording too short/long
- Solution: Use `--reanalyze` with better recording conditions

**Q: Generation seems to ignore my profile?**
A: 
- Check profile exists: `python main.py "User" --show-profile ""`
- Verify metrics are reasonable (WPM: 100-200)
- Try forcing re-analysis: `--reanalyze`

**Q: Can I manually edit my profile?**
A: Yes, but be careful:
```bash
# Edit profile JSON file
nano user_profiles/username.json

# Or use Python
import json
with open('user_profiles/username.json', 'r+') as f:
    profile = json.load(f)
    profile['words_per_minute'] = 175
    f.seek(0)
    json.dump(profile, f, indent=2)
```

---

## Getting Help

### Resources

1. **Documentation**
   - [ARCHITECTURE.md](ARCHITECTURE.md) - System design
   - [CODE_DOCUMENTATION.md](CODE_DOCUMENTATION.md) - Code reference
   - [FLOW_GUIDE.md](FLOW_GUIDE.md) - Process flows

2. **Ollama Documentation**
   - Official docs: [https://ollama.ai/docs](https://ollama.ai/docs)
   - Model library: [https://ollama.ai/library](https://ollama.ai/library)

3. **PyAudio Documentation**
   - Official docs: [https://people.csail.mit.edu/hubert/pyaudio/](https://people.csail.mit.edu/hubert/pyaudio/)

### Community Support

```bash
# Check logs for errors
ls -la recordings/
ls -la user_profiles/

# Verify installation
python -c "import sys; print(f'Python: {sys.version}')"
ollama --version
pip list | grep -E 'ollama|pyaudio'
```

---

## Next Steps

### Beginner Path
1. ✅ Install dependencies
2. ✅ Create your first profile
3. ✅ Generate a short speech (3-5 min)
4. ✅ Save speeches to files
5. ✅ Experiment with different topics

### Intermediate Path
1. ✅ Try different LLM models
2. ✅ Manage multiple profiles
3. ✅ Customize configuration
4. ✅ Batch generate speeches
5. ✅ Integrate into workflow

### Advanced Path
1. ✅ Modify code for custom analysis
2. ✅ Integrate real speech-to-text
3. ✅ Create automation scripts
4. ✅ Set up remote Ollama server
5. ✅ Contribute improvements

---

## Appendix

### Quick Reference Card

```bash
# Basic Commands
python main.py "User" "Topic" -d 5              # Generate speech
python main.py --list-users                      # List users
python main.py "User" --show-profile ""          # View profile
python main.py "User" "Topic" -d 5 --reanalyze   # Update profile

# With Output
python main.py "User" "Topic" -d 5 -o file.txt   # Save to file

# Ollama Commands
ollama serve                                      # Start server
ollama list                                       # List models
ollama pull model_name                            # Download model
ollama rm model_name                              # Remove model
```

### File Locations

```
personalized_speech_generator/
├── user_profiles/          # JSON profile files
├── recordings/             # WAV audio files
├── speeches/              # Generated speeches (if using -o)
├── config.py              # Configuration
└── .env                   # Environment variables
```

### Default Values

| Setting | Default Value |
|---------|--------------|
| Duration | 5 minutes |
| Sample Rate | 16000 Hz |
| Channels | 1 (mono) |
| Ollama Host | http://localhost:11434 |
| Ollama Model | llama2 |
| Words per minute | 150 (if no profile) |
| Vocabulary Level | intermediate (if no profile) |

---

## Conclusion

You now have everything you need to use the Personalized Speech Generator effectively! 

**Remember:**
- First-time setup takes 2-5 minutes
- Subsequent generations are fast (~30 seconds)
- Your speaking style is preserved across all speeches
- Everything runs locally and privately

**Happy speech generating! 🎤**
