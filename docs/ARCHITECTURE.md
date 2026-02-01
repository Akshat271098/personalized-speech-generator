# Personalized Speech Generator - Architecture

## Overview

The Personalized Speech Generator is a sophisticated pipeline that creates customized speeches tailored to an individual's speaking style, pace, and vocabulary preferences. Unlike traditional speech generators that produce generic content, this system analyzes a user's speech characteristics and generates content optimized for their natural delivery.

## System Architecture

### High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                     │
│                         (main.py)                            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                  Orchestration Layer                         │
│                 (speech_generator.py)                        │
│  - Workflow coordination                                     │
│  - State management                                          │
│  - Component integration                                     │
└──┬────────────┬─────────────┬─────────────┬─────────────────┘
   │            │             │             │
   ▼            ▼             ▼             ▼
┌──────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐
│Ollama│  │  Audio   │  │  Voice   │  │    User      │
│Client│  │ Recorder │  │ Analyzer │  │   Profile    │
│      │  │          │  │          │  │   Manager    │
└──┬───┘  └────┬─────┘  └────┬─────┘  └──────┬───────┘
   │           │             │               │
   ▼           ▼             ▼               ▼
┌──────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐
│ LLM  │  │ PyAudio  │  │  WAV     │  │  JSON Files  │
│ API  │  │ Library  │  │ Analysis │  │   Storage    │
└──────┘  └──────────┘  └──────────┘  └──────────────┘
```

## Core Components

### 1. **Main Entry Point** (`main.py`)
**Purpose**: Command-line interface and application entry point

**Key Responsibilities**:
- Parse command-line arguments
- Handle user commands (generate, list users, show profile)
- Initialize and coordinate the speech generation pipeline
- Output formatting and file saving

**Interfaces**:
- CLI arguments: username, topic, duration, flags
- File output for generated speeches

---

### 2. **Speech Generator** (`speech_generator.py`)
**Purpose**: Central orchestrator for the entire workflow

**Key Responsibilities**:
- Coordinate all pipeline stages
- Manage workflow for new vs existing users
- Handle errors and edge cases
- Provide status updates to users

**Key Methods**:
- `run()`: Main entry point
- `process_new_user()`: Complete workflow for first-time users
- `process_existing_user()`: Quick generation for returning users
- `generate_test_speech()`: Create analysis speech
- `record_user_speech()`: Capture audio input
- `analyze_user_speech()`: Process recordings
- `generate_personalized_speech()`: Create final output

**Dependencies**: All other core modules

---

### 3. **Ollama Client** (`ollama_client.py`)
**Purpose**: Interface with Ollama API for LLM operations

**Key Responsibilities**:
- Generate test speeches for user analysis
- Create personalized speeches based on user profiles
- Analyze speech quality using LLM
- Handle API communication and error handling

**Key Methods**:
- `generate_test_speech()`: Create 1-minute analysis speech
- `generate_personalized_speech()`: Generate tailored content
- `analyze_speech_with_llm()`: LLM-based speech analysis

**Configuration**:
- Host: `http://localhost:11434` (default)
- Model: `llama2` (configurable)

**Note**: Speech-to-text functionality is noted as requiring separate implementation (e.g., Whisper)

---

### 4. **Audio Recorder** (`audio_recorder.py`)
**Purpose**: Capture and save audio from microphone

**Key Responsibilities**:
- Record audio from system microphone
- Save recordings in WAV format
- Calculate recording duration
- Provide multiple recording modes (fixed duration, user-controlled)

**Key Methods**:
- `start_recording()`: Initialize audio capture
- `record_chunk()`: Capture audio segment
- `stop_recording()`: End capture
- `save_recording()`: Write to file
- `record_until_enter()`: User-controlled recording
- `get_audio_duration()`: Calculate duration

**Audio Specifications**:
- Format: WAV (PCM 16-bit)
- Sample Rate: 16000 Hz (configurable)
- Channels: 1 (mono)
- Chunk Size: 1024 frames

**Context Manager**: Supports `with` statement for automatic cleanup

---

### 5. **Voice Analyzer** (`voice_analyzer.py`)
**Purpose**: Analyze speech characteristics from audio using acoustic analysis

**Key Responsibilities**:
- Extract acoustic features using librosa (pitch, energy, rhythm)
- Analyze speaking rate with actual pause detection
- Assess pitch variability and expressiveness
- Calculate energy patterns and dynamic range
- Determine voice quality indicators
- Classify speaking style based on acoustic features
- Create comprehensive speech profiles

**Key Methods**:
- `load_audio()`: Load audio file using librosa
- `extract_acoustic_features()`: Extract prosodic features from audio
- `get_audio_duration()`: Extract duration from WAV files
- `calculate_words_per_minute()`: Compute speaking rate
- `analyze_vocabulary()`: Assess language complexity
- `calculate_avg_sentence_length()`: Sentence structure analysis
- `determine_speech_style()`: Formality assessment
- `create_speech_profile()`: Comprehensive profile with acoustic features
- `parse_llm_analysis()`: Extract metrics from LLM responses

**Acoustic Analysis Features**:
- **Pitch Analysis**: Mean, std, min, max, range, variability (monotone vs expressive)
- **Speaking Rate**: Actual pauses detected, speech-to-pause ratio, pause frequency
- **Energy/Intensity**: Mean energy, dynamic range in dB
- **Rhythm**: Tempo (BPM), rhythmic patterns
- **Voice Quality**: Zero crossing rate (breathiness indicator), spectral features
- **Derived Metrics**: Speaking style, expressiveness, pace classifications

**Analysis Metrics**:
- Words per minute (WPM)
- Vocabulary level (basic/intermediate/advanced)
- Average sentence length
- Speech style (formal/casual/balanced)
- Pronunciation accuracy
- Fluency assessment
- Speaking pace (fast/moderate/slow with pause patterns)
- Expressiveness (highly expressive/moderate/understated)
- Acoustic speaking style (deliberate/dynamic/expressive/monotone/balanced)

**Technology**:
- librosa: Audio feature extraction and analysis
- NumPy: Numerical computations
- SciPy: Signal processing (via librosa)
- Wave: WAV file format handling

---

### 6. **User Profile Manager** (`user_profile.py`)
**Purpose**: Persistent storage and retrieval of user speech profiles

**Key Responsibilities**:
- Save user profiles to disk
- Load existing profiles
- Manage profile history
- Provide profile summaries
- User CRUD operations

**Key Methods**:
- `save_profile()`: Store profile with history
- `load_profile()`: Retrieve user data
- `user_exists()`: Check profile existence
- `get_profile_summary()`: Human-readable profile
- `get_profile_for_speech_generation()`: Formatted for LLM
- `list_all_users()`: Enumerate registered users
- `delete_profile()`: Remove user data

**Storage Format**:
- Format: JSON
- Location: `./user_profiles/` directory
- Naming: `{username}.json`
- Includes history of past analyses

**Profile Structure**:
```json
{
  "username": "john_doe",
  "last_updated": "2026-02-02T10:30:00",
  "words_per_minute": 165,
  "vocabulary_level": "intermediate",
  "avg_sentence_length": 14.5,
  "speech_style": "balanced",
  "pronunciation_accuracy": "good",
  "fluency": "fluent",
  "history": [...]
}
```

---

### 7. **Configuration** (`config.py`)
**Purpose**: Centralized configuration management

**Key Responsibilities**:
- Load environment variables
- Define default values
- Create required directories
- Provide configuration constants

**Configuration Categories**:
- **Ollama Settings**: Host URL, model name
- **Audio Settings**: Sample rate, channels, chunk size
- **Directory Settings**: User profiles, recordings
- **Test Speech Settings**: Duration, topic type

**Environment Support**: Uses `.env` file for customization

---

## Data Flow

### New User Workflow

```
1. User Request
   │
   ├─> Username: "Alice"
   ├─> Topic: "Climate Change"
   └─> Duration: 5 minutes
        │
        ▼
2. Generate Test Speech (Ollama)
   │
   ├─> LLM generates 1-min abstract speech
   └─> Speech displayed to user
        │
        ▼
3. Record User Audio
   │
   ├─> User reads test speech aloud
   └─> Audio saved as WAV file
        │
        ▼
4. Analyze Speech
   │
   ├─> Transcription (placeholder/Whisper)
   ├─> Extract acoustic features (librosa)
   │   ├─> Pitch analysis (F0 tracking)
   │   ├─> Pause detection & speaking rate
   │   ├─> Energy/intensity patterns
   │   ├─> Rhythm and tempo
   │   └─> Voice quality metrics
   ├─> Calculate WPM, vocabulary, style
   └─> Optional LLM-enhanced analysis
        │
        ▼
5. Save Profile
   │
   └─> Profile stored as alice.json
        │
        ▼
6. Generate Personalized Speech
   │
   ├─> Load user profile
   ├─> LLM generates custom speech
   └─> Return personalized content
```

### Existing User Workflow

```
1. User Request
   │
   ├─> Username: "Alice" (exists)
   ├─> Topic: "Artificial Intelligence"
   └─> Duration: 3 minutes
        │
        ▼
2. Load Profile
   │
   └─> Retrieve alice.json
        │
        ▼
3. Generate Personalized Speech
   │
   ├─> Use stored preferences
   ├─> LLM generates custom speech
   └─> Return personalized content
```

---

## Design Patterns

### 1. **Facade Pattern**
- `SpeechGenerator` acts as a facade, hiding complexity of individual components
- Provides simple `run()` method for complete workflow

### 2. **Strategy Pattern**
- Recording strategies: fixed duration vs user-controlled
- Analysis strategies: basic metrics vs LLM-enhanced

### 3. **Context Manager Pattern**
- `AudioRecorder` implements context manager for resource cleanup
- Ensures proper PyAudio termination

### 4. **Repository Pattern**
- `UserProfileManager` abstracts data persistence
- Hides JSON file storage implementation details

---

## Technology Stack

### Core Technologies
- **Python 3.7+**: Primary language
- **Ollama**: Local LLM inference
- **PyAudio**: Audio capture and processing
- **Wave**: WAV file manipulation

### Dependencies
```
ollama>=0.1.0          # LLM API client
pyaudio>=0.2.13        # Audio I/O
wave>=0.0.2            # WAV file handling
python-dotenv>=1.0.0   # Environment configuration
pydantic>=2.0.0        # Data validation (future use)
librosa>=0.10.0        # Audio feature extraction and analysis
numpy>=1.24.0          # Numerical computing
scipy>=1.10.0          # Scientific computing (librosa dependency)
```

### External Services
- **Ollama Server**: Must be running locally on port 11434
- **Microphone**: System audio input device
- **Speech-to-Text**: Requires separate implementation (e.g., OpenAI Whisper)

---

## Scalability Considerations

### Current Limitations
1. **Local Storage**: JSON files for profiles (not suitable for large-scale)
2. **Single User**: No concurrent request handling
3. **No Speech-to-Text**: Placeholder implementation for transcription
4. **Local LLM Only**: Depends on Ollama availability

### Future Enhancements
1. **Database Integration**: Replace JSON with SQL/NoSQL database
2. **Cloud Storage**: Store recordings in S3/Cloud Storage
3. **API Service**: REST API for multi-user access
4. **Real STT**: Integrate Whisper or cloud STT services
5. **Async Processing**: Queue-based processing for recordings
6. **Caching**: Cache LLM responses for common requests

---

## Security Considerations

### Current Implementation
- Local file storage (low security risk)
- No authentication/authorization
- No encryption of stored data

### Production Requirements
1. **User Authentication**: Implement login/auth system
2. **Data Encryption**: Encrypt audio files and profiles at rest
3. **Access Control**: Role-based permissions
4. **Secure Communication**: HTTPS for any API endpoints
5. **Data Privacy**: GDPR/privacy compliance for voice data
6. **Input Validation**: Sanitize all user inputs

---

## Error Handling

### Strategy
- Graceful degradation when LLM analysis fails
- Default profiles for missing user data
- Clear error messages to users
- Exception logging for debugging

### Key Error Scenarios
1. **Ollama Unavailable**: Clear error message with setup instructions
2. **Microphone Access**: PyAudio initialization failure handling
3. **File I/O Errors**: Permissions, disk space issues
4. **Invalid User Input**: Validation and user-friendly feedback

---

## Testing Strategy

### Unit Tests
- Individual component testing
- Mock external dependencies (Ollama, PyAudio)
- Test edge cases and error conditions

### Integration Tests
- End-to-end workflow testing
- Component interaction validation
- File I/O verification

### Manual Testing
- Audio recording quality
- LLM output quality
- User experience flow

---

## Deployment

### Prerequisites
1. Python 3.7 or higher
2. Ollama installed and running
3. Microphone access permissions
4. Sufficient disk space for recordings

### Setup Steps
1. Clone repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and configure
4. Verify Ollama is running: `ollama list`
5. Test microphone: `python -m audio_recorder`

### Running
```bash
# New user
python main.py "John Doe" "Climate Change" --duration 5

# Existing user
python main.py "John Doe" "Artificial Intelligence" --duration 3

# List users
python main.py --list-users

# Show profile
python main.py "John Doe" --show-profile
```

---

## Monitoring and Maintenance

### Logging
- Console output for user feedback
- Error logging for debugging
- Performance metrics (future)

### Maintenance Tasks
1. Clean old recordings periodically
2. Back up user profiles
3. Update Ollama models
4. Monitor disk usage

---

## Future Roadmap

### Phase 1: Core Improvements
- [ ] Integrate real speech-to-text (Whisper)
- [ ] Enhanced error handling
- [ ] Better profile analysis

### Phase 2: User Experience
- [ ] Web interface (Flask/FastAPI)
- [ ] Real-time progress feedback
- [ ] Speech preview/editing

### Phase 3: Advanced Features
- [ ] Multi-language support
- [ ] Voice cloning for TTS
- [ ] Collaborative speech writing
- [ ] Mobile application

### Phase 4: Enterprise Features
- [ ] Multi-tenant architecture
- [ ] API gateway
- [ ] Analytics dashboard
- [ ] Advanced security features
