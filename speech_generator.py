"""Speech generator orchestration module."""
from pathlib import Path
from typing import Dict, Any, Tuple
from ollama_client import OllamaClient
from audio_recorder import AudioRecorder
from voice_analyzer import VoiceAnalyzer
from user_profile import UserProfileManager


class SpeechGenerator:
    """Main orchestrator for personalized speech generation pipeline."""
    
    def __init__(self):
        """Initialize speech generator with all required components."""
        self.ollama_client = OllamaClient()
        self.voice_analyzer = VoiceAnalyzer()
        self.profile_manager = UserProfileManager()
    
    def generate_test_speech(self) -> str:
        """
        Generate a test speech for user analysis.
        
        Returns:
            str: Test speech text
        """
        print("\n📝 Generating test speech...")
        test_speech = self.ollama_client.generate_test_speech()
        print("✅ Test speech generated!")
        return test_speech
    
    def record_user_speech(self, username: str, test_speech: str) -> Tuple[Path, float]:
        """
        Record user reading the test speech.
        
        Args:
            username: User's name
            test_speech: Test speech text to be read
            
        Returns:
            Tuple of (audio_file_path, duration_seconds)
        """
        print("\n🎤 Preparing to record...")
        print("\n" + "="*60)
        print("Please read the following speech aloud:")
        print("="*60)
        print(test_speech)
        print("="*60)
        print("\nPress Enter when you're ready to start recording...")
        input()
        
        with AudioRecorder() as recorder:
            filename = f"{username}_test_recording.wav"
            audio_path = recorder.record_until_enter(filename)
            duration = recorder.get_audio_duration()
        
        return audio_path, duration
    
    def analyze_user_speech(
        self,
        audio_file_path: Path,
        test_speech: str,
        use_llm_analysis: bool = True
    ) -> Dict[str, Any]:
        """
        Analyze user's speech characteristics.
        
        Args:
            audio_file_path: Path to recorded audio
            test_speech: Original test speech text
            use_llm_analysis: Whether to use LLM for enhanced analysis
            
        Returns:
            Dict containing speech analysis
        """
        print("\n🔍 Analyzing speech characteristics...")
        
        # Get audio duration
        duration = self.voice_analyzer.get_audio_duration(audio_file_path)
        
        # Simulate transcription (in production, use actual speech-to-text)
        print("   Transcribing audio... (simulated)")
        transcribed_text = self.voice_analyzer.simple_transcription_simulation(
            audio_file_path,
            test_speech
        )
        
        # Perform basic analysis
        print("   Computing speech metrics...")
        profile = self.voice_analyzer.create_speech_profile(
            audio_file_path,
            transcribed_text,
            test_speech
        )
        
        # Enhanced LLM analysis (optional)
        if use_llm_analysis:
            try:
                print("   Running LLM-based analysis...")
                llm_analysis = self.ollama_client.analyze_speech_with_llm(
                    transcribed_text,
                    test_speech,
                    duration
                )
                
                # Parse and merge LLM analysis
                parsed = self.voice_analyzer.parse_llm_analysis(
                    llm_analysis.get('analysis_text', '')
                )
                profile.update(parsed)
            except Exception as e:
                print(f"   ⚠️  LLM analysis failed: {e}")
        
        print("✅ Analysis complete!")
        return profile
    
    def generate_personalized_speech(
        self,
        username: str,
        topic: str,
        duration_minutes: int
    ) -> str:
        """
        Generate personalized speech for a user.
        
        Args:
            username: User's name
            topic: Speech topic
            duration_minutes: Desired speech duration
            
        Returns:
            str: Generated personalized speech
        """
        print(f"\n📝 Generating {duration_minutes}-minute speech on '{topic}'...")
        
        # Load user profile
        user_profile = self.profile_manager.get_profile_for_speech_generation(username)
        
        # Generate speech
        speech = self.ollama_client.generate_personalized_speech(
            topic,
            duration_minutes,
            user_profile
        )
        
        print("✅ Personalized speech generated!")
        return speech
    
    def process_new_user(
        self,
        username: str,
        topic: str,
        duration_minutes: int,
        use_llm_analysis: bool = True
    ) -> str:
        """
        Complete workflow for a new user.
        
        Args:
            username: User's name
            topic: Speech topic
            duration_minutes: Desired speech duration
            use_llm_analysis: Whether to use LLM for analysis
            
        Returns:
            str: Generated personalized speech
        """
        print(f"\n🆕 Processing new user: {username}")
        print("="*60)
        
        # Step 1: Generate test speech
        test_speech = self.generate_test_speech()
        
        # Step 2: Record user reading test speech
        audio_path, duration = self.record_user_speech(username, test_speech)
        
        # Step 3: Analyze speech characteristics
        profile = self.analyze_user_speech(audio_path, test_speech, use_llm_analysis)
        
        # Step 4: Save user profile
        self.profile_manager.save_profile(username, profile)
        print(self.profile_manager.get_profile_summary(username))
        
        # Step 5: Generate personalized speech
        speech = self.generate_personalized_speech(username, topic, duration_minutes)
        
        return speech
    
    def process_existing_user(
        self,
        username: str,
        topic: str,
        duration_minutes: int
    ) -> str:
        """
        Generate speech for an existing user.
        
        Args:
            username: User's name
            topic: Speech topic
            duration_minutes: Desired speech duration
            
        Returns:
            str: Generated personalized speech
        """
        print(f"\n👤 Processing existing user: {username}")
        print("="*60)
        
        # Show existing profile
        print(self.profile_manager.get_profile_summary(username))
        
        # Generate personalized speech
        speech = self.generate_personalized_speech(username, topic, duration_minutes)
        
        return speech
    
    def run(
        self,
        username: str,
        topic: str,
        duration_minutes: int,
        force_reanalysis: bool = False
    ) -> str:
        """
        Main entry point for speech generation.
        
        Args:
            username: User's name
            topic: Speech topic
            duration_minutes: Desired speech duration
            force_reanalysis: Force re-analysis even for existing users
            
        Returns:
            str: Generated personalized speech
        """
        print("\n" + "="*60)
        print("🎯 PERSONALIZED SPEECH GENERATOR")
        print("="*60)
        
        # Check if user exists
        user_exists = self.profile_manager.user_exists(username)
        
        if user_exists and not force_reanalysis:
            speech = self.process_existing_user(username, topic, duration_minutes)
        else:
            if force_reanalysis:
                print(f"\n♻️  Re-analyzing user profile...")
            speech = self.process_new_user(username, topic, duration_minutes)
        
        print("\n" + "="*60)
        print("✅ PROCESS COMPLETE")
        print("="*60)
        
        return speech
