# Personalized Speech Generator - Code Documentation

## Table of Contents
1. [Module Overview](#module-overview)
2. [Configuration (config.py)](#configuration-configpy)
3. [Ollama Client (ollama_client.py)](#ollama-client-ollama_clientpy)
4. [Audio Recorder (audio_recorder.py)](#audio-recorder-audio_recorderpy)
5. [Voice Analyzer (voice_analyzer.py)](#voice-analyzer-voice_analyzerpy)
6. [User Profile Manager (user_profile.py)](#user-profile-manager-user_profilepy)
7. [Speech Generator (speech_generator.py)](#speech-generator-speech_generatorpy)
8. [Main Entry Point (main.py)](#main-entry-point-mainpy)

---

## Module Overview

### Dependency Graph
```
main.py
  └─→ speech_generator.py
       ├─→ ollama_client.py ────→ config.py
       ├─→ audio_recorder.py ───→ config.py
       ├─→ voice_analyzer.py ───→ (no dependencies)
       └─→ user_profile.py ─────→ config.py
```

### Import Structure
All modules can be imported independently, but the typical flow is through `main.py` → `speech_generator.py`.

---

## Configuration (config.py)

### Purpose
Centralized configuration management using environment variables with sensible defaults.

### Classes
None (module-level configuration)

### Key Variables

#### Ollama Configuration
```python
OLLAMA_HOST: str = "http://localhost:11434"
```
- **Description**: URL for Ollama API server
- **Environment Variable**: `OLLAMA_HOST`
- **Default**: "http://localhost:11434"

```python
OLLAMA_MODEL: str = "llama2"
```
- **Description**: LLM model name to use
- **Environment Variable**: `OLLAMA_MODEL`
- **Default**: "llama2"
- **Options**: Any Ollama-supported model (llama2, mistral, codellama, etc.)

#### Audio Configuration
```python
SAMPLE_RATE: int = 16000
```
- **Description**: Audio sample rate in Hz
- **Environment Variable**: `SAMPLE_RATE`
- **Default**: 16000
- **Range**: 8000-48000 (typical)

```python
CHANNELS: int = 1
```
- **Description**: Number of audio channels
- **Environment Variable**: `CHANNELS`
- **Default**: 1 (mono)
- **Options**: 1 (mono) or 2 (stereo)

```python
CHUNK_SIZE: int = 1024
```
- **Description**: Audio buffer chunk size in frames
- **Environment Variable**: `CHUNK_SIZE`
- **Default**: 1024

#### Directory Configuration
```python
BASE_DIR: Path
```
- **Description**: Project base directory
- **Calculated**: Automatically set to script parent directory

```python
USER_PROFILES_DIR: Path = "./user_profiles"
```
- **Description**: Directory for storing user profiles
- **Environment Variable**: `USER_PROFILES_DIR`
- **Default**: "./user_profiles"
- **Auto-Created**: Yes

```python
RECORDINGS_DIR: Path = "./recordings"
```
- **Description**: Directory for storing audio recordings
- **Environment Variable**: `RECORDINGS_DIR`
- **Default**: "./recordings"
- **Auto-Created**: Yes

#### Test Speech Configuration
```python
TEST_SPEECH_DURATION: int = 1
```
- **Description**: Duration of test speech in minutes
- **Default**: 1

```python
TEST_SPEECH_TOPIC: str = "abstract concept"
```
- **Description**: Type of topic for test speech
- **Default**: "abstract concept"

### Usage Example
```python
import config

# Access configuration
print(config.OLLAMA_HOST)
print(config.USER_PROFILES_DIR)

# Directories are automatically created
# No manual initialization needed
```

---

## Ollama Client (ollama_client.py)

### Purpose
Interface layer for all LLM operations using Ollama API.

### Class: `OllamaClient`

#### Initialization
```python
def __init__(self, host: str = None, model: str = None)
```
**Parameters**:
- `host` (str, optional): Ollama server URL. Defaults to `config.OLLAMA_HOST`
- `model` (str, optional): Model name. Defaults to `config.OLLAMA_MODEL`

**Example**:
```python
# Use defaults from config
client = OllamaClient()

# Custom configuration
client = OllamaClient(
    host="http://custom-host:11434",
    model="mistral"
)
```

#### Methods

##### `generate_test_speech()`
```python
def generate_test_speech(self) -> str
```
**Purpose**: Generate a 1-minute test speech for user analysis.

**Returns**: `str` - Generated test speech text

**Behavior**:
- Creates abstract, thought-provoking content
- Targets ~150 words (1 minute at average pace)
- Includes varied vocabulary and sentence structures
- No additional commentary, just speech text

**Example**:
```python
client = OllamaClient()
test_speech = client.generate_test_speech()
print(test_speech)
```

**Prompt Strategy**:
- Requests abstract topics (time, consciousness, creativity)
- Specifies word count based on speaking rate
- Asks for varied vocabulary and sentence structures

##### `generate_personalized_speech()`
```python
def generate_personalized_speech(
    self, 
    topic: str, 
    duration_minutes: int,
    user_profile: Dict[str, Any]
) -> str
```
**Purpose**: Generate customized speech based on user's speaking characteristics.

**Parameters**:
- `topic` (str): Speech topic
- `duration_minutes` (int): Desired speech duration in minutes
- `user_profile` (Dict): User's speech analysis data

**Returns**: `str` - Personalized speech text

**User Profile Keys**:
- `words_per_minute` (float): Speaking rate
- `vocabulary_level` (str): basic/intermediate/advanced
- `avg_sentence_length` (float): Preferred sentence length
- `speech_style` (str): formal/casual/balanced

**Example**:
```python
profile = {
    'words_per_minute': 165,
    'vocabulary_level': 'intermediate',
    'avg_sentence_length': 14,
    'speech_style': 'balanced'
}

speech = client.generate_personalized_speech(
    topic="Climate Change",
    duration_minutes=5,
    user_profile=profile
)
```

**Prompt Engineering**:
- Calculates target word count: `words_per_minute * duration_minutes`
- Includes all user characteristics in prompt
- Requests structured content (intro, body, conclusion)
- Emphasizes natural flow for speaking

##### `transcribe_audio()`
```python
def transcribe_audio(self, audio_file_path: str) -> str
```
**Purpose**: Placeholder for audio transcription.

**Status**: ⚠️ **Not Implemented**

**Raises**: `NotImplementedError`

**Note**: Requires integration with speech-to-text service (e.g., OpenAI Whisper)

**Future Implementation**:
```python
# Example using Whisper
import whisper
model = whisper.load_model("base")
result = model.transcribe(audio_file_path)
return result["text"]
```

##### `analyze_speech_with_llm()`
```python
def analyze_speech_with_llm(
    self, 
    transcribed_text: str,
    test_speech: str,
    audio_duration_seconds: float
) -> Dict[str, Any]
```
**Purpose**: Use LLM to analyze speech quality and characteristics.

**Parameters**:
- `transcribed_text` (str): What the user actually said
- `test_speech` (str): What they were supposed to read
- `audio_duration_seconds` (float): Recording duration

**Returns**: Dict with keys:
- `analysis_text` (str): Raw LLM analysis
- `audio_duration` (float): Duration for reference

**Analysis Metrics Requested**:
1. Words per minute
2. Vocabulary level
3. Average sentence length
4. Speech style
5. Pronunciation accuracy
6. Fluency assessment
7. Notable patterns

**Example**:
```python
analysis = client.analyze_speech_with_llm(
    transcribed_text="In the realm of time...",
    test_speech="In the realm of time...",
    audio_duration_seconds=62.5
)
print(analysis['analysis_text'])
```

**Note**: Returns raw analysis text that should be parsed by `VoiceAnalyzer.parse_llm_analysis()`

---

## Audio Recorder (audio_recorder.py)

### Purpose
Capture audio from microphone and save to WAV files.

### Class: `AudioRecorder`

#### Initialization
```python
def __init__(
    self,
    sample_rate: int = None,
    channels: int = None,
    chunk_size: int = None
)
```
**Parameters**:
- `sample_rate` (int, optional): Audio sample rate. Defaults to `config.SAMPLE_RATE`
- `channels` (int, optional): Channel count. Defaults to `config.CHANNELS`
- `chunk_size` (int, optional): Buffer size. Defaults to `config.CHUNK_SIZE`

**Example**:
```python
# Use defaults
recorder = AudioRecorder()

# Custom settings
recorder = AudioRecorder(
    sample_rate=44100,
    channels=2,
    chunk_size=2048
)
```

#### Methods

##### `start_recording()`
```python
def start_recording(self) -> None
```
**Purpose**: Initialize audio stream and begin capturing.

**Side Effects**:
- Creates PyAudio stream
- Sets `is_recording` flag to True
- Clears frame buffer
- Opens microphone input

**Example**:
```python
recorder = AudioRecorder()
recorder.start_recording()
# Recording is now active
```

##### `record_chunk()`
```python
def record_chunk(self) -> bytes
```
**Purpose**: Capture a single audio chunk.

**Returns**: `bytes` - Raw audio data

**Raises**: `RuntimeError` if recording not started

**Example**:
```python
recorder.start_recording()
for _ in range(100):  # Record 100 chunks
    chunk = recorder.record_chunk()
```

##### `stop_recording()`
```python
def stop_recording(self) -> None
```
**Purpose**: Stop audio capture and close stream.

**Side Effects**:
- Stops and closes audio stream
- Sets `is_recording` to False
- Preserves captured frames

**Example**:
```python
recorder.start_recording()
# ... recording ...
recorder.stop_recording()
```

##### `save_recording()`
```python
def save_recording(
    self, 
    filename: str = None, 
    output_dir: Path = None
) -> Path
```
**Purpose**: Save captured audio to WAV file.

**Parameters**:
- `filename` (str, optional): Output filename. Auto-generated if None
- `output_dir` (Path, optional): Output directory. Defaults to `config.RECORDINGS_DIR`

**Returns**: `Path` - Path to saved file

**Raises**: `RuntimeError` if no frames recorded

**Filename Generation**: `recording_YYYYMMDD_HHMMSS.wav`

**Example**:
```python
recorder = AudioRecorder()
recorder.start_recording()
# ... recording ...
recorder.stop_recording()
filepath = recorder.save_recording("my_speech.wav")
print(f"Saved to: {filepath}")
```

##### `record_with_duration()`
```python
def record_with_duration(
    self, 
    duration_seconds: int, 
    filename: str = None
) -> Path
```
**Purpose**: Record for a specific duration automatically.

**Parameters**:
- `duration_seconds` (int): Recording duration
- `filename` (str, optional): Output filename

**Returns**: `Path` - Path to saved file

**Example**:
```python
recorder = AudioRecorder()
# Record exactly 10 seconds
filepath = recorder.record_with_duration(10, "test.wav")
```

##### `record_until_enter()`
```python
def record_until_enter(self, filename: str = None) -> Path
```
**Purpose**: Record until user presses Enter.

**Parameters**:
- `filename` (str, optional): Output filename

**Returns**: `Path` - Path to saved file

**Implementation**: Uses background thread for non-blocking recording

**Example**:
```python
recorder = AudioRecorder()
print("Press Enter to stop...")
filepath = recorder.record_until_enter("user_speech.wav")
```

##### `get_audio_duration()`
```python
def get_audio_duration(self) -> float
```
**Purpose**: Calculate duration of recorded audio.

**Returns**: `float` - Duration in seconds

**Example**:
```python
recorder = AudioRecorder()
# ... record and stop ...
duration = recorder.get_audio_duration()
print(f"Recorded {duration:.2f} seconds")
```

##### `cleanup()`
```python
def cleanup(self) -> None
```
**Purpose**: Release PyAudio resources.

**Called Automatically**: When using context manager

**Example**:
```python
recorder = AudioRecorder()
try:
    # ... use recorder ...
finally:
    recorder.cleanup()
```

#### Context Manager Support
```python
with AudioRecorder() as recorder:
    filepath = recorder.record_until_enter()
# Automatic cleanup
```

---

## Voice Analyzer (voice_analyzer.py)

### Purpose
Analyze speech characteristics from audio files using acoustic feature extraction with librosa and text analysis.

### Class: `VoiceAnalyzer`

#### Initialization
```python
def __init__(self)
```
**Attributes**:
- `sr` (int): Sample rate, defaults to 16000 Hz (updated when loading audio)

#### Audio Loading Methods

##### `load_audio()`
```python
def load_audio(self, audio_file_path: Path) -> Tuple[np.ndarray, int]
```
**Purpose**: Load audio file using librosa for acoustic analysis.

**Parameters**:
- `audio_file_path` (Path): Path to audio file

**Returns**: 
- Tuple of (audio_data as numpy array, sample_rate)

**Side Effects**: Updates `self.sr` with actual sample rate

**Example**:
```python
analyzer = VoiceAnalyzer()
y, sr = analyzer.load_audio(Path("recording.wav"))
print(f"Loaded {len(y)} samples at {sr} Hz")
```

##### `get_audio_duration()`
```python
def get_audio_duration(self, audio_file_path: Path) -> float
```
**Purpose**: Extract duration from WAV file using wave module.

**Parameters**:
- `audio_file_path` (Path): Path to WAV file

**Returns**: `float` - Duration in seconds

**Example**:
```python
analyzer = VoiceAnalyzer()
duration = analyzer.get_audio_duration(Path("recording.wav"))
print(f"{duration:.2f} seconds")
```

#### Acoustic Feature Extraction

##### `extract_acoustic_features()`
```python
def extract_acoustic_features(self, audio_file_path: Path) -> Dict[str, Any]
```
**Purpose**: Extract comprehensive acoustic features from audio using librosa.

**Parameters**:
- `audio_file_path` (Path): Path to audio file

**Returns**: Dict containing acoustic features

**Features Extracted**:

1. **Pitch (F0) Analysis**:
   - `pitch_mean_hz`: Average pitch in Hz
   - `pitch_std_hz`: Pitch standard deviation
   - `pitch_min_hz`: Minimum pitch
   - `pitch_max_hz`: Maximum pitch
   - `pitch_range_hz`: Pitch range (max - min)
   - `pitch_variability`: Coefficient of variation (std/mean)
   
2. **Speaking Rate & Pauses**:
   - `total_duration_seconds`: Total audio length
   - `speech_duration_seconds`: Actual speaking time (non-silent)
   - `pause_duration_seconds`: Total pause time
   - `num_pauses`: Number of pauses detected (>100ms)
   - `speech_to_pause_ratio`: Ratio of speech to pause time
   - `pause_frequency_per_minute`: Pauses per minute
   
3. **Energy/Intensity**:
   - `energy_mean`: Mean RMS energy
   - `energy_std`: Energy standard deviation
   - `energy_dynamic_range_db`: Dynamic range in decibels
   
4. **Rhythm**:
   - `tempo_bpm`: Detected tempo in beats per minute
   
5. **Voice Quality**:
   - `zero_crossing_rate_mean`: Mean ZCR (breathiness indicator)
   - `zero_crossing_rate_std`: ZCR variation
   - `spectral_centroid_mean`: Brightness of voice
   - `spectral_rolloff_mean`: High-frequency content
   
6. **Derived Classifications**:
   - `speaking_style`: Acoustic speaking style classification
   - `expressiveness`: Vocal expressiveness level
   - `pace`: Speaking pace classification

**Detection Parameters**:
- Pitch range: 75-500 Hz (normal human speech)
- Silence threshold: 30 dB (top_db parameter)
- Minimum pause: 100 ms

**Example**:
```python
analyzer = VoiceAnalyzer()
features = analyzer.extract_acoustic_features(Path("recording.wav"))

print(f"Pitch: {features['pitch_mean_hz']:.1f} Hz")
print(f"Pitch variability: {features['pitch_variability']:.3f}")
print(f"Speaking style: {features['speaking_style']}")
print(f"Pauses per minute: {features['pause_frequency_per_minute']:.1f}")
print(f"Speech/pause ratio: {features['speech_to_pause_ratio']:.1f}")
```

##### `_classify_speaking_style()`
```python
def _classify_speaking_style(self, features: Dict[str, Any]) -> str
```
**Purpose**: Classify speaking style based on acoustic features.

**Parameters**:
- `features` (Dict): Acoustic features dictionary

**Returns**: Speaking style classification

**Classifications**:
- "deliberate and measured": High pause frequency (>15/min) + low pitch variability (<0.15)
- "dynamic and flowing": Low pause frequency (<8/min) + high pitch variability (>0.25)
- "highly expressive": Very high pitch variability (>0.3)
- "monotone and steady": Very low pitch variability (<0.1)
- "balanced and natural": Default for other patterns

**Example**:
```python
features = {'pause_frequency_per_minute': 18, 'pitch_variability': 0.12}
style = analyzer._classify_speaking_style(features)
# Returns: "deliberate and measured"
```

##### `_classify_expressiveness()`
```python
def _classify_expressiveness(self, features: Dict[str, Any]) -> str
```
**Purpose**: Classify vocal expressiveness level.

**Parameters**:
- `features` (Dict): Acoustic features dictionary

**Returns**: Expressiveness level

**Classifications**:
- "highly expressive": pitch_variability > 0.3 OR energy_range > 30 dB
- "moderately expressive": pitch_variability > 0.2 OR energy_range > 20 dB
- "understated": Otherwise

**Example**:
```python
features = {'pitch_variability': 0.35, 'energy_dynamic_range_db': 25}
expr = analyzer._classify_expressiveness(features)
# Returns: "highly expressive"
```

##### `_classify_pace()`
```python
def _classify_pace(self, features: Dict[str, Any]) -> str
```
**Purpose**: Classify speaking pace.

**Parameters**:
- `features` (Dict): Acoustic features dictionary

**Returns**: Pace classification

**Classifications**:
- "fast with few pauses": ratio > 15 AND pause_freq < 8/min
- "slow with frequent pauses": ratio < 5 OR pause_freq > 20/min
- "moderate with deliberate pauses": pause_freq > 12/min
- "steady and consistent": Default

**Example**:
```python
features = {'speech_to_pause_ratio': 18, 'pause_frequency_per_minute': 5}
pace = analyzer._classify_pace(features)
# Returns: "fast with few pauses"
```

#### Text Analysis Methods

##### `count_words()`
```python
def count_words(self, text: str) -> int
```
**Purpose**: Count words in text using simple whitespace splitting.

**Parameters**:
- `text` (str): Text to analyze

**Returns**: `int` - Word count

**Example**:
```python
analyzer = VoiceAnalyzer()
count = analyzer.count_words("Hello world, this is a test.")
# Returns: 6
```

##### `calculate_words_per_minute()`
```python
def calculate_words_per_minute(
    self, 
    text: str, 
    duration_seconds: float
) -> float
```
**Purpose**: Calculate speaking rate.

**Parameters**:
- `text` (str): Transcribed speech
- `duration_seconds` (float): Audio duration

**Returns**: `float` - Words per minute (WPM)

**Formula**: `(word_count / duration_seconds) * 60`

**Example**:
```python
analyzer = VoiceAnalyzer()
wpm = analyzer.calculate_words_per_minute(
    text="Hello world...",  # 150 words
    duration_seconds=60.0
)
# Returns: 150.0
```

##### `analyze_vocabulary()`
```python
def analyze_vocabulary(self, text: str) -> str
```
**Purpose**: Assess vocabulary complexity level.

**Parameters**:
- `text` (str): Text to analyze

**Returns**: `str` - "basic", "intermediate", or "advanced"

**Heuristics**:
- Unique word ratio (vocabulary diversity)
- Average word length

**Thresholds**:
- **Advanced**: avg_word_length > 6 AND unique_ratio > 0.6
- **Intermediate**: avg_word_length > 5 OR unique_ratio > 0.5
- **Basic**: Otherwise

**Example**:
```python
analyzer = VoiceAnalyzer()
level = analyzer.analyze_vocabulary(
    "Sophisticated vocabulary demonstrates lexical diversity."
)
# Returns: "advanced"
```

**Note**: Production systems should use proper lexical databases (e.g., COCA, AWL)

##### `calculate_avg_sentence_length()`
```python
def calculate_avg_sentence_length(self, text: str) -> float
```
**Purpose**: Calculate average words per sentence.

**Parameters**:
- `text` (str): Text to analyze

**Returns**: `float` - Average sentence length in words

**Sentence Detection**: Splits on `.`, `!`, `?`

**Example**:
```python
analyzer = VoiceAnalyzer()
avg_len = analyzer.calculate_avg_sentence_length(
    "Hello world. This is a test. How are you?"
)
# Returns: ~3.67 (11 words / 3 sentences)
```

##### `determine_speech_style()`
```python
def determine_speech_style(self, text: str) -> str
```
**Purpose**: Identify formality level from text.

**Parameters**:
- `text` (str): Text to analyze

**Returns**: `str` - "formal", "casual", or "balanced"

**Detection Strategy**:
- **Contractions**: n't, 'm, 're, 've, 'll, 'd
- **Formal indicators**: therefore, furthermore, moreover, consequently, thus

**Logic**:
- Formal: Has formal words, no contractions
- Casual: Has contractions, no formal words
- Balanced: Mix of both or neither

**Example**:
```python
analyzer = VoiceAnalyzer()

style1 = analyzer.determine_speech_style(
    "It's great! We're excited."
)
# Returns: "casual"

style2 = analyzer.determine_speech_style(
    "Therefore, we must proceed accordingly."
)
# Returns: "formal"
```

##### `parse_llm_analysis()`
```python
def parse_llm_analysis(self, analysis_text: str) -> Dict[str, Any]
```
**Purpose**: Extract structured metrics from LLM analysis response.

**Parameters**:
- `analysis_text` (str): Raw LLM output

**Returns**: Dict with extracted metrics:
- `words_per_minute` (float)
- `vocabulary_level` (str)
- `avg_sentence_length` (float)
- `speech_style` (str)
- `pronunciation_accuracy` (str)
- `fluency` (str)
- `full_analysis` (str)

**Parsing Method**: Regex pattern matching

**Example**:
```python
analyzer = VoiceAnalyzer()
llm_output = """
Words per minute: 165
Vocabulary level: intermediate
Average sentence length: 14.5
...
"""
metrics = analyzer.parse_llm_analysis(llm_output)
print(metrics['words_per_minute'])  # 165.0
```

##### `create_speech_profile()`
```python
def create_speech_profile(
    self,
    audio_file_path: Path,
    transcribed_text: str,
    test_speech: str,
    llm_analysis: Dict[str, Any] = None
) -> Dict[str, Any]
```
**Purpose**: Create comprehensive speech profile combining acoustic and text analysis.

**Parameters**:
- `audio_file_path` (Path): Path to audio recording
- `transcribed_text` (str): Transcribed speech
- `test_speech` (str): Original test speech
- `llm_analysis` (Dict, optional): Additional LLM analysis

**Returns**: Dict containing complete profile:

**Profile Structure**:
```python
{
    # Metadata
    'timestamp': '2026-02-02T10:30:00',
    
    # Text-based metrics
    'words_per_minute': 165.0,
    'vocabulary_level': 'intermediate',
    'avg_sentence_length': 14.5,
    'speech_style': 'balanced',
    'word_count': 150,
    
    # Acoustic features (full dictionary)
    'acoustic_features': {
        'pitch_mean_hz': 180.5,
        'pitch_variability': 0.23,
        'pause_frequency_per_minute': 12.5,
        'speech_to_pause_ratio': 8.5,
        'energy_dynamic_range_db': 22.3,
        # ... all other acoustic features
    },
    
    # Acoustic-derived summaries
    'speaking_pace': 'steady and consistent',
    'expressiveness': 'moderately expressive',
    'speaking_style_acoustic': 'balanced and natural',
    
    # Raw data
    'test_speech': '...',
    'transcribed_text': '...'
}
```

**Example**:
```python
analyzer = VoiceAnalyzer()

profile = analyzer.create_speech_profile(
    audio_file_path=Path("recording.wav"),
    transcribed_text="In the realm of time...",
    test_speech="In the realm of time...",
    llm_analysis={'analysis_text': '...'}
)

print(f"WPM: {profile['words_per_minute']}")
print(f"Pitch variability: {profile['acoustic_features']['pitch_variability']}")
print(f"Speaking pace: {profile['speaking_pace']}")
print(f"Expressiveness: {profile['expressiveness']}")
```

**Note**: This is the primary method for creating user profiles. It combines all analysis methods.

##### `simple_transcription_simulation()`
```python
def simple_transcription_simulation(
    self,
    audio_file_path: Path,
    reference_text: str
) -> str
```
**Purpose**: Placeholder for transcription (testing only).

**Status**: ⚠️ Returns reference text unchanged

**Parameters**:
- `audio_file_path` (Path): Audio file (unused in simulation)
- `reference_text` (str): Expected text

**Returns**: `str` - Reference text (no actual transcription)

**Production**: Replace with actual speech-to-text (e.g., Whisper)

**Example**:
```python
# Testing only - not production ready
transcription = analyzer.simple_transcription_simulation(
    Path("recording.wav"),
    "Expected text"
)
# Returns: "Expected text"
```

**Example**:
```python
analyzer = VoiceAnalyzer()
llm_output = """
Words per minute: 165
Vocabulary level: intermediate
Average sentence length: 14.5
...
"""
metrics = analyzer.parse_llm_analysis(llm_output)
print(metrics['words_per_minute'])  # 165.0
```

##### `create_speech_profile()`
```python
def create_speech_profile(
    self,
    audio_file_path: Path,
    transcribed_text: str,
    test_speech: str,
    llm_analysis: Dict[str, Any] = None
) -> Dict[str, Any]
```
**Purpose**: Create comprehensive user speech profile.

**Parameters**:
- `audio_file_path` (Path): Path to audio recording
- `transcribed_text` (str): What user said
- `test_speech` (str): Original test speech
- `llm_analysis` (Dict, optional): LLM analysis results

**Returns**: Dict containing complete profile:
```python
{
    'timestamp': '2026-02-02T10:30:00',
    'audio_duration_seconds': 62.5,
    'words_per_minute': 165.0,
    'vocabulary_level': 'intermediate',
    'avg_sentence_length': 14.5,
    'speech_style': 'balanced',
    'word_count': 172,
    'test_speech': '...',
    'transcribed_text': '...',
    # Plus any LLM-enhanced metrics
}
```

**Example**:
```python
analyzer = VoiceAnalyzer()
profile = analyzer.create_speech_profile(
    audio_file_path=Path("recording.wav"),
    transcribed_text="In the realm...",
    test_speech="In the realm...",
    llm_analysis=llm_results
)
```

##### `simple_transcription_simulation()`
```python
def simple_transcription_simulation(
    self,
    audio_file_path: Path,
    reference_text: str
) -> str
```
**Purpose**: Placeholder for testing without real STT.

**Parameters**:
- `audio_file_path` (Path): Audio file (not actually used)
- `reference_text` (str): Expected text

**Returns**: `str` - Reference text (unchanged)

**Note**: Replace with actual speech-to-text in production

---

## User Profile Manager (user_profile.py)

### Purpose
Persistent storage and retrieval of user speech profiles.

### Class: `UserProfileManager`

#### Initialization
```python
def __init__(self, profiles_dir: Path = None)
```
**Parameters**:
- `profiles_dir` (Path, optional): Storage directory. Defaults to `config.USER_PROFILES_DIR`

**Side Effects**: Creates profiles directory if it doesn't exist

#### Methods

##### `user_exists()`
```python
def user_exists(self, username: str) -> bool
```
**Purpose**: Check if user has a saved profile.

**Parameters**:
- `username` (str): User's name

**Returns**: `bool` - True if profile exists

**Example**:
```python
manager = UserProfileManager()
if manager.user_exists("john_doe"):
    print("Welcome back!")
```

##### `save_profile()`
```python
def save_profile(
    self, 
    username: str, 
    profile_data: Dict[str, Any]
) -> Path
```
**Purpose**: Save or update user profile with history tracking.

**Parameters**:
- `username` (str): User's name
- `profile_data` (Dict): Profile information

**Returns**: `Path` - Path to saved file

**Behavior**:
- Adds `username` and `last_updated` fields
- Preserves history of previous profiles
- Creates directory if needed

**Example**:
```python
manager = UserProfileManager()
profile = {
    'words_per_minute': 165,
    'vocabulary_level': 'intermediate',
    # ...
}
filepath = manager.save_profile("john_doe", profile)
```

##### `load_profile()`
```python
def load_profile(self, username: str) -> Optional[Dict[str, Any]]
```
**Purpose**: Load user's profile from disk.

**Parameters**:
- `username` (str): User's name

**Returns**: Dict with profile data, or None if not found

**Example**:
```python
manager = UserProfileManager()
profile = manager.load_profile("john_doe")
if profile:
    print(f"WPM: {profile['words_per_minute']}")
```

##### `get_profile_summary()`
```python
def get_profile_summary(self, username: str) -> Optional[str]
```
**Purpose**: Get human-readable profile summary.

**Parameters**:
- `username` (str): User's name

**Returns**: Formatted string with profile details, or None if not found

**Example**:
```python
manager = UserProfileManager()
summary = manager.get_profile_summary("john_doe")
print(summary)
# Output:
# User Profile: john_doe
# ==================================================
# Last Updated: 2026-02-02T10:30:00
# Speaking Rate: 165 words/minute
# ...
```

##### `delete_profile()`
```python
def delete_profile(self, username: str) -> bool
```
**Purpose**: Remove user profile.

**Parameters**:
- `username` (str): User's name

**Returns**: `bool` - True if deleted, False if not found

**Example**:
```python
manager = UserProfileManager()
if manager.delete_profile("john_doe"):
    print("Profile deleted")
```

##### `list_all_users()`
```python
def list_all_users(self) -> list
```
**Purpose**: Get list of all registered users.

**Returns**: Sorted list of usernames

**Example**:
```python
manager = UserProfileManager()
users = manager.list_all_users()
for user in users:
    print(f"- {user}")
```

##### `get_profile_for_speech_generation()`
```python
def get_profile_for_speech_generation(
    self, 
    username: str
) -> Dict[str, Any]
```
**Purpose**: Get profile formatted for LLM speech generation.

**Parameters**:
- `username` (str): User's name

**Returns**: Dict with relevant metrics (returns defaults if user not found)

**Default Values**:
```python
{
    'words_per_minute': 150,
    'vocabulary_level': 'intermediate',
    'avg_sentence_length': 15,
    'speech_style': 'balanced'
}
```

**Example**:
```python
manager = UserProfileManager()
profile = manager.get_profile_for_speech_generation("john_doe")
# Always returns a valid profile (defaults if needed)
```

---

## Speech Generator (speech_generator.py)

### Purpose
Main orchestrator that coordinates all components for the complete workflow.

### Class: `SpeechGenerator`

#### Initialization
```python
def __init__(self)
```
Initializes all required components:
- `OllamaClient`
- `VoiceAnalyzer`
- `UserProfileManager`

#### Methods

##### `generate_test_speech()`
```python
def generate_test_speech(self) -> str
```
**Purpose**: Generate test speech for user analysis.

**Returns**: `str` - Test speech text

**User Feedback**: Prints status messages

##### `record_user_speech()`
```python
def record_user_speech(
    self, 
    username: str, 
    test_speech: str
) -> Tuple[Path, float]
```
**Purpose**: Display test speech and record user reading it.

**Parameters**:
- `username` (str): User's name
- `test_speech` (str): Test speech to display

**Returns**: Tuple of `(audio_file_path, duration_seconds)`

**User Interaction**:
1. Displays test speech
2. Waits for user to press Enter
3. Records audio until user presses Enter again

##### `analyze_user_speech()`
```python
def analyze_user_speech(
    self,
    audio_file_path: Path,
    test_speech: str,
    use_llm_analysis: bool = True
) -> Dict[str, Any]
```
**Purpose**: Analyze recorded speech characteristics.

**Parameters**:
- `audio_file_path` (Path): Recorded audio
- `test_speech` (str): Original text
- `use_llm_analysis` (bool): Enable LLM-enhanced analysis

**Returns**: Dict with complete speech profile

**Process**:
1. Get audio duration
2. Transcribe audio (simulated)
3. Compute basic metrics
4. Optionally run LLM analysis
5. Merge all results

##### `generate_personalized_speech()`
```python
def generate_personalized_speech(
    self,
    username: str,
    topic: str,
    duration_minutes: int
) -> str
```
**Purpose**: Generate customized speech for user.

**Parameters**:
- `username` (str): User's name
- `topic` (str): Speech topic
- `duration_minutes` (int): Desired duration

**Returns**: `str` - Personalized speech text

##### `process_new_user()`
```python
def process_new_user(
    self,
    username: str,
    topic: str,
    duration_minutes: int,
    use_llm_analysis: bool = True
) -> str
```
**Purpose**: Complete workflow for first-time user.

**Parameters**:
- `username` (str): User's name
- `topic` (str): Speech topic
- `duration_minutes` (int): Desired duration
- `use_llm_analysis` (bool): Enable LLM analysis

**Returns**: `str` - Final personalized speech

**Steps**:
1. Generate test speech
2. Record user reading
3. Analyze speech
4. Save profile
5. Generate personalized speech

##### `process_existing_user()`
```python
def process_existing_user(
    self,
    username: str,
    topic: str,
    duration_minutes: int
) -> str
```
**Purpose**: Quick generation for returning user.

**Parameters**:
- `username` (str): User's name
- `topic` (str): Speech topic
- `duration_minutes` (int): Desired duration

**Returns**: `str` - Personalized speech

**Steps**:
1. Load existing profile
2. Generate personalized speech

##### `run()`
```python
def run(
    self,
    username: str,
    topic: str,
    duration_minutes: int,
    force_reanalysis: bool = False
) -> str
```
**Purpose**: Main entry point - routes to appropriate workflow.

**Parameters**:
- `username` (str): User's name
- `topic` (str): Speech topic
- `duration_minutes` (int): Desired duration
- `force_reanalysis` (bool): Force profile regeneration

**Returns**: `str` - Generated personalized speech

**Logic**:
- If user exists AND not force_reanalysis: `process_existing_user()`
- Otherwise: `process_new_user()`

**Example**:
```python
generator = SpeechGenerator()
speech = generator.run(
    username="john_doe",
    topic="Climate Change",
    duration_minutes=5,
    force_reanalysis=False
)
print(speech)
```

---

## Main Entry Point (main.py)

### Purpose
Command-line interface for the application.

### Function: `main()`
```python
def main() -> None
```

### Command-Line Arguments

#### Positional Arguments
```bash
python main.py USERNAME TOPIC
```
- `username`: User's name (required unless using flags)
- `topic`: Speech topic (required unless using flags)

#### Optional Arguments
```bash
--duration, -d INT
```
- Desired speech duration in minutes
- Default: 5
- Range: 1-60

```bash
--reanalyze, -r
```
- Force profile re-analysis for existing users
- No value required (flag)

```bash
--list-users, -l
```
- List all registered users
- Standalone command

```bash
--show-profile, -s
```
- Display profile for specified user
- Requires `username` argument

```bash
--output, -o PATH
```
- Save generated speech to file
- Example: `--output my_speech.txt`

### Usage Examples

#### Generate speech for new user
```bash
python main.py "John Doe" "Climate Change" --duration 5
```

#### Generate for existing user
```bash
python main.py "John Doe" "Artificial Intelligence" --duration 3
```

#### Force re-analysis
```bash
python main.py "John Doe" "Technology" --duration 7 --reanalyze
```

#### List all users
```bash
python main.py --list-users
```

#### Show user profile
```bash
python main.py "John Doe" --show-profile ""
```

#### Save output to file
```bash
python main.py "John Doe" "Education" -d 10 -o speeches/education.txt
```

### Error Handling
- Invalid duration: Exits with error message
- Keyboard interrupt: Graceful shutdown
- Component errors: Prints error and traceback

### Output Format
```
==================================================
🎯 PERSONALIZED SPEECH GENERATOR
==================================================

[Process steps with status indicators]

==================================================
📄 YOUR PERSONALIZED SPEECH
==================================================
[Generated speech content]
==================================================

💾 Speech saved to: [path]
```

---

## Best Practices

### Error Handling
```python
try:
    speech = generator.run(...)
except KeyboardInterrupt:
    print("Process interrupted")
except Exception as e:
    logger.error(f"Error: {e}")
    raise
```

### Resource Management
```python
# Use context managers
with AudioRecorder() as recorder:
    recorder.record_until_enter()
```

### Configuration
```python
# Always use config module
from config import OLLAMA_HOST, USER_PROFILES_DIR

# Don't hardcode paths or settings
```

### Type Hints
```python
def my_function(text: str, count: int = 5) -> List[str]:
    pass
```

### Documentation
- All public methods have docstrings
- Include parameter types and return types
- Provide usage examples

---

## Testing

### Unit Test Example
```python
import unittest
from voice_analyzer import VoiceAnalyzer

class TestVoiceAnalyzer(unittest.TestCase):
    def setUp(self):
        self.analyzer = VoiceAnalyzer()
    
    def test_count_words(self):
        text = "Hello world"
        self.assertEqual(self.analyzer.count_words(text), 2)
    
    def test_calculate_wpm(self):
        text = " ".join(["word"] * 150)  # 150 words
        wpm = self.analyzer.calculate_words_per_minute(text, 60.0)
        self.assertEqual(wpm, 150.0)
```

### Integration Test Example
```python
def test_full_workflow():
    generator = SpeechGenerator()
    # Mock components as needed
    speech = generator.run("test_user", "Test Topic", 1)
    assert len(speech) > 0
```

---

## Troubleshooting

### Common Issues

**Ollama Connection Error**
```python
# Error: Connection refused to localhost:11434
# Solution: Ensure Ollama is running
# Terminal: ollama serve
```

**PyAudio Installation Issues**
```bash
# macOS
brew install portaudio
pip install pyaudio

# Linux
sudo apt-get install portaudio19-dev
pip install pyaudio
```

**Microphone Permission Denied**
```python
# Error: OSError: [Errno -9997]
# Solution: Grant microphone permissions in System Preferences
```

**File Not Found Errors**
```python
# Ensure directories exist
from pathlib import Path
Path("user_profiles").mkdir(exist_ok=True)
```

---

## Performance Considerations

### Memory Management
- Audio data stored in memory during recording
- Large recordings may consume significant RAM
- Clean up AudioRecorder after use

### LLM Response Time
- Test speech generation: ~5-10 seconds
- Personalized speech: ~10-30 seconds (depending on length)
- LLM analysis: ~5-15 seconds

### File I/O
- Profile loading/saving: <100ms
- WAV file operations: ~50-200ms

---

## Future Improvements

### Code Quality
- [ ] Add comprehensive type hints
- [ ] Implement proper logging
- [ ] Add input validation decorators
- [ ] Create abstract base classes

### Features
- [ ] Async LLM calls
- [ ] Batch processing
- [ ] Real-time progress tracking
- [ ] Profile comparison tools

### Testing
- [ ] Increase unit test coverage to 80%+
- [ ] Add integration tests
- [ ] Performance benchmarks
- [ ] Load testing

---

## Version History

### v1.0.0 (Current)
- Initial implementation
- Core workflow complete
- Basic analysis features
- JSON-based storage

### Planned Updates
- v1.1.0: Real speech-to-text integration
- v1.2.0: Web interface
- v2.0.0: Multi-language support
