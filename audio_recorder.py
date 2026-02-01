"""Audio recording module for capturing user speech."""
import pyaudio
import wave
from pathlib import Path
from datetime import datetime
import config


class AudioRecorder:
    """Records audio from microphone and saves to file."""
    
    def __init__(
        self,
        sample_rate: int = None,
        channels: int = None,
        chunk_size: int = None
    ):
        """
        Initialize audio recorder.
        
        Args:
            sample_rate: Audio sample rate in Hz (defaults to config.SAMPLE_RATE)
            channels: Number of audio channels (defaults to config.CHANNELS)
            chunk_size: Size of audio chunks (defaults to config.CHUNK_SIZE)
        """
        self.sample_rate = sample_rate or config.SAMPLE_RATE
        self.channels = channels or config.CHANNELS
        self.chunk_size = chunk_size or config.CHUNK_SIZE
        self.format = pyaudio.paInt16
        
        self.audio = pyaudio.PyAudio()
        self.frames = []
        self.is_recording = False
    
    def start_recording(self) -> None:
        """Start recording audio from microphone."""
        self.frames = []
        self.is_recording = True
        
        self.stream = self.audio.open(
            format=self.format,
            channels=self.channels,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.chunk_size
        )
        
        print("🎤 Recording started... Press Enter when done speaking.")
    
    def record_chunk(self) -> bytes:
        """
        Record a single chunk of audio.
        
        Returns:
            bytes: Audio data chunk
        """
        if not self.is_recording:
            raise RuntimeError("Recording not started. Call start_recording() first.")
        
        data = self.stream.read(self.chunk_size, exception_on_overflow=False)
        self.frames.append(data)
        return data
    
    def stop_recording(self) -> None:
        """Stop recording audio."""
        if not self.is_recording:
            return
        
        self.is_recording = False
        self.stream.stop_stream()
        self.stream.close()
        print("⏹️  Recording stopped.")
    
    def save_recording(self, filename: str = None, output_dir: Path = None) -> Path:
        """
        Save the recorded audio to a WAV file.
        
        Args:
            filename: Output filename (auto-generated if None)
            output_dir: Output directory (defaults to config.RECORDINGS_DIR)
            
        Returns:
            Path: Path to the saved audio file
        """
        if not self.frames:
            raise RuntimeError("No audio data to save. Record audio first.")
        
        output_dir = output_dir or config.RECORDINGS_DIR
        output_dir.mkdir(exist_ok=True)
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"recording_{timestamp}.wav"
        
        if not filename.endswith('.wav'):
            filename += '.wav'
        
        filepath = output_dir / filename
        
        with wave.open(str(filepath), 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(self.audio.get_sample_size(self.format))
            wf.setframerate(self.sample_rate)
            wf.writeframes(b''.join(self.frames))
        
        print(f"💾 Recording saved to: {filepath}")
        return filepath
    
    def record_with_duration(self, duration_seconds: int, filename: str = None) -> Path:
        """
        Record audio for a specific duration.
        
        Args:
            duration_seconds: Recording duration in seconds
            filename: Output filename (auto-generated if None)
            
        Returns:
            Path: Path to the saved audio file
        """
        self.start_recording()
        
        num_chunks = int(self.sample_rate / self.chunk_size * duration_seconds)
        
        print(f"Recording for {duration_seconds} seconds...")
        for i in range(num_chunks):
            self.record_chunk()
            if (i + 1) % (self.sample_rate // self.chunk_size) == 0:
                elapsed = (i + 1) // (self.sample_rate // self.chunk_size)
                print(f"  {elapsed}/{duration_seconds} seconds...")
        
        self.stop_recording()
        return self.save_recording(filename)
    
    def record_until_enter(self, filename: str = None) -> Path:
        """
        Record audio until user presses Enter.
        
        Args:
            filename: Output filename (auto-generated if None)
            
        Returns:
            Path: Path to the saved audio file
        """
        import threading
        
        self.start_recording()
        
        # Recording in background thread
        stop_event = threading.Event()
        
        def record_loop():
            while not stop_event.is_set():
                try:
                    self.record_chunk()
                except:
                    break
        
        record_thread = threading.Thread(target=record_loop)
        record_thread.start()
        
        # Wait for user to press Enter
        input()
        
        stop_event.set()
        record_thread.join()
        self.stop_recording()
        
        return self.save_recording(filename)
    
    def get_audio_duration(self) -> float:
        """
        Get the duration of recorded audio in seconds.
        
        Returns:
            float: Duration in seconds
        """
        if not self.frames:
            return 0.0
        
        total_frames = len(self.frames) * self.chunk_size
        return total_frames / self.sample_rate
    
    def cleanup(self) -> None:
        """Clean up audio resources."""
        if self.is_recording:
            self.stop_recording()
        self.audio.terminate()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.cleanup()
