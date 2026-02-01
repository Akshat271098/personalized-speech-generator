"""Voice analysis module for analyzing speech characteristics using acoustic analysis."""
import wave
import json
import numpy as np
import librosa
from pathlib import Path
from typing import Dict, Any, Tuple, List
from datetime import datetime
import re


class VoiceAnalyzer:
    """Analyzes speech characteristics from audio files using acoustic feature extraction."""
    
    def __init__(self):
        """Initialize voice analyzer."""
        self.sr = 16000  # Default sample rate, will be updated from audio file
    
    def load_audio(self, audio_file_path: Path) -> Tuple[np.ndarray, int]:
        """
        Load audio file using librosa.
        
        Args:
            audio_file_path: Path to the audio file
            
        Returns:
            Tuple of (audio_data, sample_rate)
        """
        y, sr = librosa.load(str(audio_file_path), sr=None)
        self.sr = sr
        return y, sr
    
    def get_audio_duration(self, audio_file_path: Path) -> float:
        """
        Get the duration of an audio file in seconds.
        
        Args:
            audio_file_path: Path to the audio file
            
        Returns:
            float: Duration in seconds
        """
        with wave.open(str(audio_file_path), 'rb') as wf:
            frames = wf.getnframes()
            rate = wf.getframerate()
            duration = frames / float(rate)
        
        return duration
    
    def count_words(self, text: str) -> int:
        """
        Count words in text.
        
        Args:
            text: Text to analyze
            
        Returns:
            int: Word count
        """
        words = text.split()
        return len(words)
    
    def calculate_words_per_minute(self, text: str, duration_seconds: float) -> float:
        """
        Calculate speaking rate in words per minute.
        
        Args:
            text: Transcribed text
            duration_seconds: Audio duration in seconds
            
        Returns:
            float: Words per minute
        """
        word_count = self.count_words(text)
        duration_minutes = duration_seconds / 60.0
        
        if duration_minutes == 0:
            return 0.0
        
        return word_count / duration_minutes
    
    def analyze_vocabulary(self, text: str) -> str:
        """
        Analyze vocabulary level (basic/intermediate/advanced).
        
        Args:
            text: Text to analyze
            
        Returns:
            str: Vocabulary level
        """
        words = text.lower().split()
        unique_words = set(words)
        word_count = len(words)
        unique_ratio = len(unique_words) / word_count if word_count > 0 else 0
        
        # Simple heuristic based on vocabulary diversity
        # In production, you might use a proper lexical analysis tool
        avg_word_length = sum(len(w) for w in words) / word_count if word_count > 0 else 0
        
        if avg_word_length > 6 and unique_ratio > 0.6:
            return "advanced"
        elif avg_word_length > 5 or unique_ratio > 0.5:
            return "intermediate"
        else:
            return "basic"
    
    def calculate_avg_sentence_length(self, text: str) -> float:
        """
        Calculate average sentence length in words.
        
        Args:
            text: Text to analyze
            
        Returns:
            float: Average sentence length
        """
        # Split by sentence-ending punctuation
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if not sentences:
            return 0.0
        
        total_words = sum(len(s.split()) for s in sentences)
        return total_words / len(sentences)
    
    def determine_speech_style(self, text: str) -> str:
        """
        Determine speech style (formal/casual/balanced).
        
        Args:
            text: Text to analyze
            
        Returns:
            str: Speech style
        """
        # Simple heuristic based on contractions and formal indicators
        contractions = ["n't", "'m", "'re", "'ve", "'ll", "'d"]
        formal_words = ["therefore", "furthermore", "moreover", "consequently", "thus"]
        
        text_lower = text.lower()
        
        has_contractions = any(c in text_lower for c in contractions)
        has_formal = any(fw in text_lower for fw in formal_words)
        
        if has_formal and not has_contractions:
            return "formal"
        elif has_contractions and not has_formal:
            return "casual"
        else:
            return "balanced"
    
    def parse_llm_analysis(self, analysis_text: str) -> Dict[str, Any]:
        """
        Parse LLM analysis response into structured format.
        
        Args:
            analysis_text: Raw analysis text from LLM
            
        Returns:
            Dict containing parsed analysis
        """
        # Extract key metrics using regex patterns
        result = {}
        
        # Words per minute
        wpm_match = re.search(r'words[_ ]per[_ ]minute[:\s]+(\d+\.?\d*)', analysis_text, re.IGNORECASE)
        if wpm_match:
            result['words_per_minute'] = float(wpm_match.group(1))
        
        # Vocabulary level
        vocab_match = re.search(r'vocabulary[_ ]level[:\s]+(basic|intermediate|advanced)', analysis_text, re.IGNORECASE)
        if vocab_match:
            result['vocabulary_level'] = vocab_match.group(1).lower()
        
        # Average sentence length
        sent_match = re.search(r'average[_ ]sentence[_ ]length[:\s]+(\d+\.?\d*)', analysis_text, re.IGNORECASE)
        if sent_match:
            result['avg_sentence_length'] = float(sent_match.group(1))
        
        # Speech style
        style_match = re.search(r'speech[_ ]style[:\s]+(formal|casual|balanced)', analysis_text, re.IGNORECASE)
        if style_match:
            result['speech_style'] = style_match.group(1).lower()
        
        # Pronunciation accuracy
        pron_match = re.search(r'pronunciation[_ ]accuracy[:\s]+(excellent|good|needs improvement)', analysis_text, re.IGNORECASE)
        if pron_match:
            result['pronunciation_accuracy'] = pron_match.group(1).lower()
        
        # Fluency
        fluency_match = re.search(r'fluency[:\s]+(very fluent|fluent|moderate|needs practice)', analysis_text, re.IGNORECASE)
        if fluency_match:
            result['fluency'] = fluency_match.group(1).lower()
        
        result['full_analysis'] = analysis_text
        
        return result
    
    def create_speech_profile(
        self,
        audio_file_path: Path,
        transcribed_text: str,
        test_speech: str,
        llm_analysis: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Create a comprehensive speech profile from audio and transcription.
        
        Args:
            audio_file_path: Path to audio file
            transcribed_text: Transcribed speech text
            test_speech: Original test speech text
            llm_analysis: Optional LLM analysis results
            
        Returns:
            Dict containing complete speech profile with acoustic features
        """
        # Extract acoustic features using librosa
        acoustic_features = self.extract_acoustic_features(audio_file_path)
        
        # Calculate text-based metrics
        duration = acoustic_features['total_duration_seconds']
        wpm = self.calculate_words_per_minute(transcribed_text, duration)
        vocab_level = self.analyze_vocabulary(transcribed_text)
        avg_sent_length = self.calculate_avg_sentence_length(transcribed_text)
        speech_style = self.determine_speech_style(transcribed_text)
        
        profile = {
            'timestamp': datetime.now().isoformat(),
            
            # Text-based metrics
            'words_per_minute': wpm,
            'vocabulary_level': vocab_level,
            'avg_sentence_length': avg_sent_length,
            'speech_style': speech_style,
            'word_count': self.count_words(transcribed_text),
            
            # Acoustic features
            'acoustic_features': acoustic_features,
            
            # Speaking characteristics summary
            'speaking_pace': acoustic_features.get('pace', 'unknown'),
            'expressiveness': acoustic_features.get('expressiveness', 'unknown'),
            'speaking_style_acoustic': acoustic_features.get('speaking_style', 'unknown'),
            
            # Raw data
            'test_speech': test_speech,
            'transcribed_text': transcribed_text
        }
        
        # Merge with LLM analysis if provided
        if llm_analysis:
            if 'analysis_text' in llm_analysis:
                parsed = self.parse_llm_analysis(llm_analysis['analysis_text'])
                profile.update(parsed)
            else:
                profile.update(llm_analysis)
        
        return profile
    
    def simple_transcription_simulation(
        self,
        audio_file_path: Path,
        reference_text: str
    ) -> str:
        """
        Simulate transcription for testing purposes.
        In production, this should be replaced with actual speech-to-text.
        
        Args:
            audio_file_path: Path to audio file
            reference_text: Reference text (what should have been spoken)
            
        Returns:
            str: Simulated transcription
        """
        # For testing, return the reference text with minor variations
        # In production, use actual speech-to-text API
        return reference_text
    
    def extract_acoustic_features(self, audio_file_path: Path) -> Dict[str, Any]:
        """
        Extract acoustic features from audio file using librosa.
        
        Features extracted:
        - Pitch (F0): Mean, std, min, max
        - Speaking rate: Actual pauses and speech segments
        - Energy: Mean energy, dynamic range
        - Pitch variability: Monotone vs expressive
        - Rhythm patterns: Speech tempo
        - Zero crossing rate: Voice quality indicator
        
        Args:
            audio_file_path: Path to audio file
            
        Returns:
            Dict containing acoustic features
        """
        # Load audio
        y, sr = self.load_audio(audio_file_path)
        
        features = {}
        
        # 1. Pitch (F0) Analysis using piptrack
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr, fmin=75, fmax=500)
        
        # Extract pitch values where magnitude is highest
        pitch_values = []
        for t in range(pitches.shape[1]):
            index = magnitudes[:, t].argmax()
            pitch = pitches[index, t]
            if pitch > 0:  # Only voiced segments
                pitch_values.append(pitch)
        
        if pitch_values:
            features['pitch_mean_hz'] = float(np.mean(pitch_values))
            features['pitch_std_hz'] = float(np.std(pitch_values))
            features['pitch_min_hz'] = float(np.min(pitch_values))
            features['pitch_max_hz'] = float(np.max(pitch_values))
            features['pitch_range_hz'] = features['pitch_max_hz'] - features['pitch_min_hz']
            
            # Pitch variability coefficient (higher = more expressive)
            features['pitch_variability'] = features['pitch_std_hz'] / features['pitch_mean_hz']
        else:
            features['pitch_mean_hz'] = 0.0
            features['pitch_std_hz'] = 0.0
            features['pitch_min_hz'] = 0.0
            features['pitch_max_hz'] = 0.0
            features['pitch_range_hz'] = 0.0
            features['pitch_variability'] = 0.0
        
        # 2. Energy/Intensity Analysis
        rms = librosa.feature.rms(y=y)[0]
        features['energy_mean'] = float(np.mean(rms))
        features['energy_std'] = float(np.std(rms))
        features['energy_dynamic_range_db'] = float(
            20 * np.log10(np.max(rms) / (np.min(rms) + 1e-10))
        )
        
        # 3. Speaking Rate with Pause Detection
        # Detect non-silent intervals
        intervals = librosa.effects.split(y, top_db=30)  # 30dB threshold for silence
        
        speech_duration = 0
        pause_duration = 0
        num_pauses = 0
        
        for i, (start, end) in enumerate(intervals):
            speech_duration += (end - start) / sr
            
            # Calculate pause duration between speech segments
            if i > 0:
                prev_end = intervals[i-1][1]
                pause_len = (start - prev_end) / sr
                if pause_len > 0.1:  # Pauses longer than 100ms
                    pause_duration += pause_len
                    num_pauses += 1
        
        total_duration = len(y) / sr
        features['total_duration_seconds'] = float(total_duration)
        features['speech_duration_seconds'] = float(speech_duration)
        features['pause_duration_seconds'] = float(pause_duration)
        features['num_pauses'] = num_pauses
        features['speech_to_pause_ratio'] = float(
            speech_duration / (pause_duration + 1e-10)
        )
        features['pause_frequency_per_minute'] = float(
            (num_pauses / total_duration) * 60 if total_duration > 0 else 0
        )
        
        # 4. Tempo (beats per minute - proxy for rhythmic patterns)
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        features['tempo_bpm'] = float(tempo)
        
        # 5. Zero Crossing Rate (voice quality/breathiness indicator)
        zcr = librosa.feature.zero_crossing_rate(y)[0]
        features['zero_crossing_rate_mean'] = float(np.mean(zcr))
        features['zero_crossing_rate_std'] = float(np.std(zcr))
        
        # 6. Spectral Features (voice quality)
        spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
        spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]
        
        features['spectral_centroid_mean'] = float(np.mean(spectral_centroid))
        features['spectral_rolloff_mean'] = float(np.mean(spectral_rolloff))
        
        # 7. Derived Speaking Style Indicators
        features['speaking_style'] = self._classify_speaking_style(features)
        features['expressiveness'] = self._classify_expressiveness(features)
        features['pace'] = self._classify_pace(features)
        
        return features
    
    def _classify_speaking_style(self, features: Dict[str, Any]) -> str:
        """
        Classify speaking style based on acoustic features.
        
        Args:
            features: Acoustic features dictionary
            
        Returns:
            Speaking style classification
        """
        pause_freq = features.get('pause_frequency_per_minute', 0)
        pitch_var = features.get('pitch_variability', 0)
        
        if pause_freq > 15 and pitch_var < 0.15:
            return "deliberate and measured"
        elif pause_freq < 8 and pitch_var > 0.25:
            return "dynamic and flowing"
        elif pitch_var > 0.3:
            return "highly expressive"
        elif pitch_var < 0.1:
            return "monotone and steady"
        else:
            return "balanced and natural"
    
    def _classify_expressiveness(self, features: Dict[str, Any]) -> str:
        """
        Classify vocal expressiveness.
        
        Args:
            features: Acoustic features dictionary
            
        Returns:
            Expressiveness level
        """
        pitch_var = features.get('pitch_variability', 0)
        energy_range = features.get('energy_dynamic_range_db', 0)
        
        if pitch_var > 0.3 or energy_range > 30:
            return "highly expressive"
        elif pitch_var > 0.2 or energy_range > 20:
            return "moderately expressive"
        else:
            return "understated"
    
    def _classify_pace(self, features: Dict[str, Any]) -> str:
        """
        Classify speaking pace.
        
        Args:
            features: Acoustic features dictionary
            
        Returns:
            Pace classification
        """
        ratio = features.get('speech_to_pause_ratio', 0)
        pause_freq = features.get('pause_frequency_per_minute', 0)
        
        if ratio > 15 and pause_freq < 8:
            return "fast with few pauses"
        elif ratio < 5 or pause_freq > 20:
            return "slow with frequent pauses"
        elif pause_freq > 12:
            return "moderate with deliberate pauses"
        else:
            return "steady and consistent"
