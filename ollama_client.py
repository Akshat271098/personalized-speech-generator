"""Ollama API client for LLM interactions."""
import ollama
from typing import Dict, Any, Optional
import config


class OllamaClient:
    """Client for interacting with Ollama API."""
    
    def __init__(self, host: str = None, model: str = None):
        """
        Initialize Ollama client.
        
        Args:
            host: Ollama host URL (defaults to config.OLLAMA_HOST)
            model: Model name to use (defaults to config.OLLAMA_MODEL)
        """
        self.host = host or config.OLLAMA_HOST
        self.model = model or config.OLLAMA_MODEL
        self.client = ollama.Client(host=self.host)
    
    def generate_test_speech(self) -> str:
        """
        Generate a 1-minute test speech on an abstract topic.
        This speech is used to analyze user's speaking characteristics.
        
        Returns:
            str: Generated test speech text
        """
        prompt = f"""Generate a {config.TEST_SPEECH_DURATION}-minute speech on an abstract topic 
        like 'the nature of time', 'the essence of creativity', or 'the meaning of consciousness'.
        
        The speech should:
        - Be approximately {config.TEST_SPEECH_DURATION} minute(s) when read at normal pace (around 150 words per minute)
        - Include varied vocabulary to test the reader's range
        - Have varied sentence structures (short and long sentences)
        - Be clear and easy to read aloud
        - Be thought-provoking but not overly complex
        
        Provide only the speech text, no additional commentary."""
        
        response = self.client.generate(
            model=self.model,
            prompt=prompt
        )
        
        return response['response'].strip()
    
    def generate_personalized_speech(
        self, 
        topic: str, 
        duration_minutes: int,
        user_profile: Dict[str, Any]
    ) -> str:
        """
        Generate a personalized speech based on user's speaking characteristics.
        
        Args:
            topic: The topic for the speech
            duration_minutes: Desired speech duration in minutes
            user_profile: Dictionary containing user's speech analysis
            
        Returns:
            str: Generated personalized speech text
        """
        # Extract key metrics from user profile
        words_per_minute = user_profile.get('words_per_minute', 150)
        vocabulary_level = user_profile.get('vocabulary_level', 'intermediate')
        avg_sentence_length = user_profile.get('avg_sentence_length', 15)
        speech_style = user_profile.get('speech_style', 'balanced')
        
        # Calculate target word count
        target_words = int(words_per_minute * duration_minutes)
        
        prompt = f"""Generate a {duration_minutes}-minute speech on the topic: "{topic}"

        Personalize this speech for a speaker with the following characteristics:
        - Speaking pace: {words_per_minute} words per minute
        - Target word count: approximately {target_words} words
        - Vocabulary level: {vocabulary_level}
        - Average sentence length preference: {avg_sentence_length} words
        - Speech style: {speech_style}
        
        The speech should:
        - Match their natural speaking pace and vocabulary level
        - Use sentence structures that align with their preferences
        - Be engaging and well-structured with clear introduction, body, and conclusion
        - Include natural transitions between ideas
        - Be practical to read aloud
        
        Provide only the speech text, no additional commentary."""
        
        response = self.client.generate(
            model=self.model,
            prompt=prompt
        )
        
        return response['response'].strip()
    
    def transcribe_audio(self, audio_file_path: str) -> str:
        """
        Transcribe audio to text using Ollama's capabilities.
        Note: This is a placeholder. Ollama doesn't directly support audio transcription.
        In production, you might use Whisper via Ollama or another service.
        
        Args:
            audio_file_path: Path to audio file
            
        Returns:
            str: Transcribed text
        """
        # This would require a speech-to-text model like Whisper
        # For now, returning a placeholder that should be replaced with actual implementation
        raise NotImplementedError(
            "Audio transcription requires a speech-to-text model. "
            "Consider using OpenAI's Whisper or similar service."
        )
    
    def analyze_speech_with_llm(
        self, 
        transcribed_text: str,
        test_speech: str,
        audio_duration_seconds: float
    ) -> Dict[str, Any]:
        """
        Use LLM to analyze the quality and style of transcribed speech.
        
        Args:
            transcribed_text: The transcribed user speech
            test_speech: The original test speech text
            audio_duration_seconds: Duration of the audio in seconds
            
        Returns:
            Dict containing analysis results
        """
        prompt = f"""Analyze the following speech reading and provide detailed metrics:

        ORIGINAL TEXT (what they were supposed to read):
        {test_speech}
        
        TRANSCRIBED SPEECH (what they actually said):
        {transcribed_text}
        
        DURATION: {audio_duration_seconds} seconds
        
        Provide the following analysis in a structured format:
        1. Words per minute (calculate based on word count and duration)
        2. Vocabulary level (basic/intermediate/advanced based on word choices)
        3. Average sentence length
        4. Speech style (formal/casual/balanced)
        5. Pronunciation accuracy (excellent/good/needs improvement)
        6. Fluency assessment (very fluent/fluent/moderate/needs practice)
        7. Any notable speech patterns or characteristics
        
        Format your response as a JSON-like structure with these exact keys:
        words_per_minute, vocabulary_level, avg_sentence_length, speech_style, 
        pronunciation_accuracy, fluency, notable_patterns"""
        
        response = self.client.generate(
            model=self.model,
            prompt=prompt
        )
        
        # Parse the response (in production, you'd want more robust parsing)
        analysis_text = response['response']
        
        # Return structured analysis
        # Note: This is simplified. In production, use proper JSON parsing
        return {
            'analysis_text': analysis_text,
            'audio_duration': audio_duration_seconds
        }
