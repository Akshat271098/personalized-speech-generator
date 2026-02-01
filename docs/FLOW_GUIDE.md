# Personalized Speech Generator - Flow Guide

## Table of Contents
1. [Overview](#overview)
2. [User Journey Maps](#user-journey-maps)
3. [System Flow Diagrams](#system-flow-diagrams)
4. [State Transitions](#state-transitions)
5. [Error Handling Flows](#error-handling-flows)
6. [Data Flow](#data-flow)

---

## Overview

This document provides visual and narrative descriptions of how data and control flow through the Personalized Speech Generator system.

---

## User Journey Maps

### Journey 1: New User - First Speech Generation

```
┌─────────────────────────────────────────────────────────────────┐
│ START: User runs application                                    │
│ Command: python main.py "Alice" "Climate Change" --duration 5   │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: System checks for existing profile                      │
│ ❌ Profile not found for "Alice"                                │
│ ✅ Route to: process_new_user()                                 │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Generate Test Speech                                    │
│                                                                  │
│ System → LLM:                                                    │
│   "Generate 1-minute abstract speech with varied vocabulary"    │
│                                                                  │
│ LLM → System:                                                    │
│   "In the realm of consciousness, time flows like..."           │
│                                                                  │
│ Output to User:                                                  │
│   📝 Test speech generated!                                     │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: Display Test Speech & Prompt for Recording              │
│                                                                  │
│ Screen Display:                                                  │
│   ============================================================  │
│   Please read the following speech aloud:                       │
│   ============================================================  │
│   [Test speech content displayed here]                          │
│   ============================================================  │
│   Press Enter when you're ready to start recording...           │
│                                                                  │
│ User Action: Reads test speech, presses Enter                   │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Record Audio                                            │
│                                                                  │
│ System:                                                          │
│   🎤 Recording started... Press Enter when done speaking.       │
│                                                                  │
│ User: Reads speech aloud into microphone                        │
│                                                                  │
│ Audio Stream: [Capturing audio chunks continuously]             │
│                                                                  │
│ User Action: Presses Enter to stop                              │
│                                                                  │
│ System:                                                          │
│   ⏹️  Recording stopped.                                        │
│   💾 Recording saved to: recordings/alice_test_recording.wav    │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: Analyze Speech Characteristics                          │
│                                                                  │
│ 5a. Extract Audio Duration                                      │
│     Duration: 62.5 seconds                                      │
│                                                                  │
│ 5b. Transcribe Audio (Simulated)                                │
│     ⚠️  Using reference text as transcription                   │
│     Note: Real implementation would use Whisper/similar         │
│                                                                  │
│ 5c. Compute Basic Metrics                                       │
│     • Word count: 172 words                                     │
│     • WPM: (172 / 62.5) * 60 = 165.12                          │
│     • Vocabulary level: intermediate                            │
│     • Avg sentence length: 14.3 words                           │
│     • Speech style: balanced                                    │
│                                                                  │
│ 5d. Enhanced LLM Analysis (Optional)                            │
│     System → LLM:                                               │
│       "Analyze speech quality, pronunciation, fluency..."       │
│     LLM → System:                                               │
│       "Words per minute: 165, Fluency: fluent,..."             │
│                                                                  │
│ Output:                                                          │
│   ✅ Analysis complete!                                         │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: Save User Profile                                       │
│                                                                  │
│ Profile Data:                                                    │
│   {                                                              │
│     "username": "alice",                                        │
│     "words_per_minute": 165.12,                                 │
│     "vocabulary_level": "intermediate",                         │
│     "avg_sentence_length": 14.3,                                │
│     "speech_style": "balanced",                                 │
│     "timestamp": "2026-02-02T10:30:00"                          │
│   }                                                              │
│                                                                  │
│ Saved to: user_profiles/alice.json                              │
│                                                                  │
│ Output:                                                          │
│   ✅ Profile saved for user: alice                              │
│   [Profile summary displayed]                                   │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 7: Generate Personalized Speech                            │
│                                                                  │
│ System → LLM:                                                    │
│   Topic: "Climate Change"                                       │
│   Duration: 5 minutes                                           │
│   Target words: 165 * 5 = 825 words                            │
│   Vocabulary: intermediate                                      │
│   Sentence length: ~14 words                                    │
│   Style: balanced                                               │
│                                                                  │
│ LLM processes request... (10-30 seconds)                        │
│                                                                  │
│ LLM → System:                                                    │
│   [Personalized 5-minute speech on Climate Change]              │
│                                                                  │
│ Output:                                                          │
│   ✅ Personalized speech generated!                             │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 8: Display Results                                         │
│                                                                  │
│ Screen Display:                                                  │
│   ============================================================  │
│   📄 YOUR PERSONALIZED SPEECH                                   │
│   ============================================================  │
│   [Full speech content displayed]                               │
│   ============================================================  │
│                                                                  │
│ END: Process complete                                           │
└─────────────────────────────────────────────────────────────────┘

Total Time: ~2-5 minutes (mostly recording + LLM generation)
```

---

### Journey 2: Returning User - Quick Generation

```
┌─────────────────────────────────────────────────────────────────┐
│ START: User runs application                                    │
│ Command: python main.py "Alice" "AI Ethics" --duration 3        │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: Check for Existing Profile                              │
│ ✅ Profile found: user_profiles/alice.json                      │
│ ✅ Route to: process_existing_user()                            │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Load User Profile                                       │
│                                                                  │
│ Loaded Data:                                                     │
│   User Profile: alice                                           │
│   ================================================              │
│   Last Updated: 2026-02-02T10:30:00                             │
│   Speaking Rate: 165 words/minute                               │
│   Vocabulary Level: intermediate                                │
│   Average Sentence Length: 14.3 words                           │
│   Speech Style: balanced                                        │
│   ================================================              │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: Generate Personalized Speech                            │
│                                                                  │
│ System → LLM:                                                    │
│   Topic: "AI Ethics"                                            │
│   Duration: 3 minutes                                           │
│   Target words: 165 * 3 = 495 words                            │
│   [Using saved profile preferences]                             │
│                                                                  │
│ LLM → System:                                                    │
│   [Personalized 3-minute speech on AI Ethics]                   │
│                                                                  │
│ Output:                                                          │
│   ✅ Personalized speech generated!                             │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Display Results                                         │
│ [Speech displayed to user]                                      │
│ END: Process complete                                           │
└─────────────────────────────────────────────────────────────────┘

Total Time: ~10-30 seconds (just LLM generation)
```

---

## System Flow Diagrams

### Main Application Flow

```
                    ┌─────────────┐
                    │   main.py   │
                    │   main()    │
                    └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
              ▼            ▼            ▼
         ┌────────┐  ┌─────────┐  ┌─────────┐
         │--list  │  │--show   │  │Generate │
         │-users  │  │-profile │  │Speech   │
         └────┬───┘  └────┬────┘  └────┬────┘
              │           │            │
              ▼           ▼            ▼
      ┌──────────────────────────────────────┐
      │    UserProfileManager                │
      │    • list_all_users()                │
      │    • get_profile_summary()           │
      │    • (returns to user)               │
      └──────────────────────────────────────┘
                                      │
                                      ▼
                            ┌──────────────────┐
                            │ SpeechGenerator  │
                            │    run()         │
                            └────────┬─────────┘
                                     │
                      ┌──────────────┴──────────────┐
                      │                             │
                      ▼                             ▼
            ┌──────────────────┐         ┌──────────────────┐
            │ user_exists?     │         │ force_reanalysis?│
            │  NO or YES+force │         │                  │
            └────────┬─────────┘         └────────┬─────────┘
                     │                            │
                     ▼                            ▼
        ┌────────────────────┐      ┌─────────────────────┐
        │ process_new_user() │      │process_existing_user│
        └─────────┬──────────┘      └──────────┬──────────┘
                  │                            │
                  │                            │
                  └──────────┬─────────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  Return Speech │
                    └────────────────┘
```

### Component Interaction Flow

```
┌──────────────────────────────────────────────────────────────┐
│                     SpeechGenerator                          │
│                   (Orchestrator Layer)                       │
└───┬─────────┬─────────┬─────────┬────────────────────────────┘
    │         │         │         │
    │         │         │         └──────────────┐
    ▼         ▼         ▼                        ▼
┌────────┐ ┌───────┐ ┌──────────┐         ┌──────────┐
│Ollama  │ │Audio  │ │  Voice   │         │  User    │
│Client  │ │Record │ │ Analyzer │         │ Profile  │
└───┬────┘ └───┬───┘ └────┬─────┘         └────┬─────┘
    │          │          │                    │
    ▼          ▼          ▼                    ▼
┌────────┐ ┌────────┐ ┌──────────┐      ┌──────────┐
│Ollama  │ │PyAudio │ │WAV Parser│      │JSON File │
│  API   │ │Library │ │          │      │          │
└────────┘ └────────┘ └──────────┘      └──────────┘

Interaction Sequence:
1. Generate test speech        → OllamaClient
2. Record user audio          → AudioRecorder
3. Analyze audio + text       → VoiceAnalyzer
4. Save profile               → UserProfileManager
5. Generate personalized      → OllamaClient (with profile)
```

---

## State Transitions

### User Profile State Machine

```
         ┌─────────────┐
         │  NO PROFILE │ (Initial State)
         │   EXISTS    │
         └──────┬──────┘
                │
                │ User first visit
                │ run() called
                │
                ▼
    ┌───────────────────────┐
    │   PROFILE CREATION    │
    │   • Generate test     │
    │   • Record audio      │
    │   • Analyze speech    │
    └──────────┬────────────┘
               │
               │ save_profile()
               │
               ▼
    ┌───────────────────────┐
    │   PROFILE EXISTS      │◄──────┐
    │   • Can generate      │       │
    │     quick speeches    │       │
    └──────────┬────────────┘       │
               │                    │
               │ Subsequent visits  │
               │                    │
               ▼                    │
    ┌───────────────────────┐       │
    │  LOAD & USE PROFILE   │       │
    │  • Quick generation   │       │
    │  • No re-recording    │       │
    └──────────┬────────────┘       │
               │                    │
               │ User adds speech   │
               │ to history         │
               │                    │
               └────────────────────┘
                    
    Optional Path:
    ┌───────────────────────┐
    │  PROFILE EXISTS       │
    └──────────┬────────────┘
               │
               │ run(force_reanalysis=True)
               │
               ▼
    ┌───────────────────────┐
    │   REANALYZE PROFILE   │
    │   • Record again      │
    │   • Update metrics    │
    │   • Save to history   │
    └──────────┬────────────┘
               │
               └────► Back to PROFILE EXISTS
```

### Recording State Machine

```
    ┌─────────────┐
    │   IDLE      │ (AudioRecorder initialized)
    └──────┬──────┘
           │
           │ start_recording()
           │
           ▼
    ┌─────────────┐
    │  RECORDING  │◄───────┐
    │  • Stream   │        │
    │    active   │        │
    └──────┬──────┘        │
           │               │
           │ record_chunk()│
           │               │
           └───────────────┘
           │
           │ stop_recording()
           │
           ▼
    ┌─────────────┐
    │  STOPPED    │
    │  • Frames   │
    │    buffered │
    └──────┬──────┘
           │
           │ save_recording()
           │
           ▼
    ┌─────────────┐
    │   SAVED     │
    │  • File on  │
    │    disk     │
    └─────────────┘
```

---

## Error Handling Flows

### Ollama Connection Error Flow

```
User runs app
      │
      ▼
Check Ollama connection
      │
      ├─► ✅ Connected ──────► Continue normal flow
      │
      └─► ❌ Connection failed
             │
             ▼
      Display error message:
      "❌ Error: Cannot connect to Ollama
       
       Possible solutions:
       1. Start Ollama: ollama serve
       2. Check OLLAMA_HOST in .env
       3. Verify firewall settings"
             │
             ▼
      Exit with status code 1
```

### Microphone Access Error Flow

```
Start recording
      │
      ▼
Initialize PyAudio
      │
      ├─► ✅ Access granted ──► Continue recording
      │
      └─► ❌ Permission denied
             │
             ▼
      Display error message:
      "❌ Error: Microphone access denied
       
       Grant permissions:
       • macOS: System Preferences → Security
       • Linux: Check PulseAudio/ALSA
       • Windows: Settings → Privacy → Microphone"
             │
             ▼
      Exit with status code 1
```

### Profile Load Error Flow

```
load_profile(username)
      │
      ▼
Check file exists
      │
      ├─► ✅ File found
      │      │
      │      ▼
      │   Parse JSON
      │      │
      │      ├─► ✅ Valid JSON ──► Return profile
      │      │
      │      └─► ❌ Invalid JSON
      │             │
      │             ▼
      │      Log error + Return None
      │
      └─► ❌ File not found
             │
             ▼
      Return None
      (Triggers new user flow)
```

### LLM Generation Error Flow

```
generate_personalized_speech()
      │
      ▼
Call Ollama API
      │
      ├─► ✅ Success ──────────► Return speech
      │
      └─► ❌ API Error
             │
             ├─► Timeout
             │      │
             │      ▼
             │   "⏰ Request timed out
             │    Retry with shorter duration?"
             │
             ├─► Model not found
             │      │
             │      ▼
             │   "❌ Model 'X' not found
             │    Available: ollama list"
             │
             └─► Network error
                    │
                    ▼
                 "🌐 Network error
                  Check connection"
      │
      ▼
Display error + Exit or Retry
```

---

## Data Flow

### From User Input to Personalized Speech

```
┌───────────────────┐
│  USER INPUT       │
│  • Username       │
│  • Topic          │
│  • Duration       │
└─────────┬─────────┘
          │
          ▼
┌─────────────────────────────────┐
│  CHECK PROFILE                  │
│  IF exists:                     │
│    profile_data ← JSON file     │
│  ELSE:                          │
│    profile_data ← null          │
└─────────┬───────────────────────┘
          │
          ├───► IF profile_data exists
          │           │
          │           ▼
          │     ┌──────────────────┐
          │     │ SKIP TO STEP 7   │
          │     └────────┬─────────┘
          │              │
          └───► ELSE     │
                │        │
                ▼        │
         ┌──────────────────────┐
         │  STEP 1: TEST SPEECH │
         │  Input:  none        │
         │  Output: test_text   │
         └─────────┬────────────┘
                   │
                   ▼
         ┌──────────────────────┐
         │  STEP 2: RECORD      │
         │  Input:  test_text   │
         │  Output: audio_file  │
         └─────────┬────────────┘
                   │
                   ▼
         ┌──────────────────────┐
         │  STEP 3: TRANSCRIBE  │
         │  Input:  audio_file  │
         │  Output: transcript  │
         └─────────┬────────────┘
                   │
                   ▼
         ┌──────────────────────┐
         │  STEP 4: ANALYZE     │
         │  Input:  transcript  │
         │          audio_file  │
         │          test_text   │
         │  Output: metrics     │
         └─────────┬────────────┘
                   │
                   ▼
         ┌──────────────────────┐
         │  STEP 5: LLM ENHANCE │
         │  Input:  metrics     │
         │          transcript  │
         │  Output: enhanced    │
         └─────────┬────────────┘
                   │
                   ▼
         ┌──────────────────────┐
         │  STEP 6: SAVE        │
         │  Input:  enhanced    │
         │  Output: profile.json│
         └─────────┬────────────┘
                   │
                   ▼◄──────────────┘
         ┌──────────────────────┐
         │  STEP 7: GENERATE    │
         │  Input:  profile_data│
         │          topic        │
         │          duration     │
         │  Output: speech       │
         └─────────┬────────────┘
                   │
                   ▼
         ┌──────────────────────┐
         │  DISPLAY & SAVE      │
         │  Output: console     │
         │          file (opt)  │
         └──────────────────────┘
```

### Profile Data Evolution

```
Stage 1: Recording Complete
┌────────────────────────────┐
│ audio_file: recording.wav  │
│ duration: 62.5 seconds     │
│ test_speech: "In the..."   │
└────────────────────────────┘
            │
            ▼
Stage 2: Basic Analysis
┌────────────────────────────┐
│ Previous data +            │
│ word_count: 172            │
│ words_per_minute: 165.12   │
│ vocabulary_level: "inter." │
│ avg_sentence_length: 14.3  │
│ speech_style: "balanced"   │
└────────────────────────────┘
            │
            ▼
Stage 3: LLM Enhancement
┌────────────────────────────┐
│ Previous data +            │
│ pronunciation: "good"      │
│ fluency: "fluent"          │
│ notable_patterns: "..."    │
└────────────────────────────┘
            │
            ▼
Stage 4: Saved Profile
┌────────────────────────────┐
│ All previous data +        │
│ username: "alice"          │
│ timestamp: "2026-02-..."   │
│ history: []                │
└────────────────────────────┘
            │
            ▼
Stage 5: Profile for Generation
┌────────────────────────────┐
│ Extracted essentials:      │
│ • words_per_minute         │
│ • vocabulary_level         │
│ • avg_sentence_length      │
│ • speech_style             │
└────────────────────────────┘
            │
            ▼
      Sent to LLM for
   personalized generation
```

---

## Timing Diagrams

### New User Complete Flow (Timeline)

```
Time: 0s
│  User runs: python main.py "Alice" "Climate" -d 5
▼
├─ 0-2s: System initialization
│  └─ Load config, create directories
▼
├─ 2-12s: Generate test speech (Ollama)
│  └─ LLM processing: ~10s
▼
├─ 12-15s: Display test speech to user
│  └─ User reads content on screen
▼
├─ 15-75s: User reads aloud (60s estimate)
│  └─ Recording in progress
▼
├─ 75-77s: Stop recording & save file
│  └─ File I/O: ~2s
▼
├─ 77-80s: Audio analysis
│  └─ Duration extraction, word counting: ~3s
▼
├─ 80-95s: LLM analysis (optional)
│  └─ Ollama processes transcript: ~15s
▼
├─ 95-96s: Save profile
│  └─ JSON write: ~1s
▼
├─ 96-126s: Generate personalized speech
│  └─ Ollama generates 5-min speech: ~30s
▼
├─ 126-127s: Display results
│  └─ Console output: ~1s
▼
Total: ~2 minutes 7 seconds
```

### Returning User Flow (Timeline)

```
Time: 0s
│  User runs: python main.py "Alice" "AI Ethics" -d 3
▼
├─ 0-2s: System initialization
│  └─ Load config
▼
├─ 2-3s: Load user profile
│  └─ JSON read: ~1s
▼
├─ 3-23s: Generate personalized speech
│  └─ Ollama generates 3-min speech: ~20s
▼
├─ 23-24s: Display results
│  └─ Console output: ~1s
▼
Total: ~24 seconds
```

---

## Parallel Processing Opportunities

### Current Sequential Flow
```
Generate Test → Record → Analyze → Save → Generate Speech
   (10s)        (60s)     (18s)    (1s)      (30s)
Total: 119 seconds
```

### Potential Parallel Optimizations

1. **Analysis Parallelization**
   ```
   After Recording Completes:
   ├─► Basic Analysis (3s)  ┐
   └─► LLM Analysis (15s)   ├─► Merge Results (1s)
                            ┘
   Savings: ~0s (LLM dominates, but better UX)
   ```

2. **Pre-generation During Analysis**
   ```
   User is recording:
   ├─► Recording continues (60s)
   └─► Pre-load LLM model (background)
   
   Savings: ~2-5s on subsequent LLM calls
   ```

---

## Decision Trees

### Should System Reanalyze User?

```
                  ┌─────────────────┐
                  │  run() called   │
                  └────────┬────────┘
                           │
                ┌──────────▼───────────┐
                │ Does profile exist?  │
                └──┬───────────────┬───┘
              YES  │               │ NO
                   ▼               ▼
       ┌────────────────────┐  ┌────────────────┐
       │force_reanalysis==  │  │  New user flow │
       │      True?         │  │  ANALYZE       │
       └──┬─────────────┬───┘  └────────────────┘
      YES │             │ NO
          ▼             ▼
   ┌──────────────┐  ┌─────────────┐
   │  Reanalyze   │  │  Use cached │
   │  ANALYZE     │  │  NO ANALYZE │
   └──────────────┘  └─────────────┘
```

### Which Recording Method to Use?

```
                ┌────────────────────┐
                │  Need to record?   │
                └─────────┬──────────┘
                          │
             ┌────────────▼────────────┐
             │  Known duration?        │
             └───┬──────────────────┬──┘
             YES │                  │ NO
                 ▼                  ▼
    ┌─────────────────────┐  ┌──────────────────┐
    │ record_with_duration│  │ record_until_enter│
    │ • Auto-stop         │  │ • User-controlled│
    │ • Precise timing    │  │ • Flexible       │
    └─────────────────────┘  └──────────────────┘
                 │                  │
                 └────────┬─────────┘
                          ▼
                  ┌────────────────┐
                  │  Audio file    │
                  │  saved to disk │
                  └────────────────┘
```

---

## Summary

### Key Takeaways

1. **Two Main Paths**:
   - New user: Full analysis pipeline (~2 minutes)
   - Returning user: Quick generation (~24 seconds)

2. **Critical Dependencies**:
   - Ollama API must be available
   - Microphone access required for new users
   - File system write permissions needed

3. **User Interaction Points**:
   - Initial command input
   - Press Enter to start recording
   - Press Enter to stop recording
   - View results

4. **Performance Bottlenecks**:
   - LLM generation (10-30s per call)
   - User recording time (variable, ~60s typical)
   - Optional LLM analysis (15s)

5. **Error Handling**:
   - Graceful degradation (skip LLM analysis if fails)
   - Clear error messages
   - Default values for missing data

6. **State Persistence**:
   - User profiles saved to JSON
   - Audio recordings saved as WAV
   - History tracking for profile updates

---

## Navigation

- **High-Level**: See [ARCHITECTURE.md](ARCHITECTURE.md)
- **Code Details**: See [CODE_DOCUMENTATION.md](CODE_DOCUMENTATION.md)
- **Usage**: See [USAGE_GUIDE.md](USAGE_GUIDE.md)
