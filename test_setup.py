"""
Simple test script to verify installation and basic functionality.
Run this after installation to ensure everything is working.
"""

import sys
from pathlib import Path


def test_imports():
    """Test that all required modules can be imported."""
    print("\n📦 Testing imports...")
    
    try:
        import ollama
        print("  ✅ ollama")
    except ImportError as e:
        print(f"  ❌ ollama: {e}")
        return False
    
    try:
        import pyaudio
        print("  ✅ pyaudio")
    except ImportError as e:
        print(f"  ❌ pyaudio: {e}")
        return False
    
    try:
        import wave
        print("  ✅ wave")
    except ImportError as e:
        print(f"  ❌ wave: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("  ✅ python-dotenv")
    except ImportError as e:
        print(f"  ❌ python-dotenv: {e}")
        return False
    
    return True


def test_project_modules():
    """Test that all project modules can be imported."""
    print("\n🔧 Testing project modules...")
    
    modules = [
        'config',
        'ollama_client',
        'audio_recorder',
        'voice_analyzer',
        'user_profile',
        'speech_generator',
        'main'
    ]
    
    for module in modules:
        try:
            __import__(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            return False
    
    return True


def test_ollama_connection():
    """Test connection to Ollama server."""
    print("\n🌐 Testing Ollama connection...")
    
    try:
        import ollama
        from config import OLLAMA_HOST, OLLAMA_MODEL
        
        client = ollama.Client(host=OLLAMA_HOST)
        
        # Try to list models
        try:
            models = client.list()
            print(f"  ✅ Connected to Ollama at {OLLAMA_HOST}")
            print(f"  📋 Available models: {len(models.get('models', []))}")
            
            # Check if default model exists
            model_names = [m['name'] for m in models.get('models', [])]
            if any(OLLAMA_MODEL in name for name in model_names):
                print(f"  ✅ Default model '{OLLAMA_MODEL}' is available")
                return True
            else:
                print(f"  ⚠️  Default model '{OLLAMA_MODEL}' not found")
                print(f"  💡 Run: ollama pull {OLLAMA_MODEL}")
                return False
        
        except Exception as e:
            print(f"  ❌ Cannot communicate with Ollama: {e}")
            print(f"  💡 Make sure Ollama is running: ollama serve")
            return False
    
    except Exception as e:
        print(f"  ❌ Ollama test failed: {e}")
        return False


def test_audio_devices():
    """Test audio input devices."""
    print("\n🎤 Testing audio devices...")
    
    try:
        import pyaudio
        
        p = pyaudio.PyAudio()
        
        input_devices = []
        for i in range(p.get_device_count()):
            info = p.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                input_devices.append((i, info['name']))
        
        if input_devices:
            print(f"  ✅ Found {len(input_devices)} input device(s)")
            for idx, name in input_devices:
                print(f"     [{idx}] {name}")
            return True
        else:
            print("  ❌ No input devices found")
            print("  💡 Check microphone connection and permissions")
            return False
        
        p.terminate()
    
    except Exception as e:
        print(f"  ❌ Audio test failed: {e}")
        return False


def test_directories():
    """Test that required directories exist or can be created."""
    print("\n📁 Testing directories...")
    
    try:
        from config import USER_PROFILES_DIR, RECORDINGS_DIR
        
        for dir_name, dir_path in [
            ("User profiles", USER_PROFILES_DIR),
            ("Recordings", RECORDINGS_DIR)
        ]:
            if dir_path.exists():
                print(f"  ✅ {dir_name} directory exists: {dir_path}")
            else:
                print(f"  ⚠️  {dir_name} directory doesn't exist, will be created: {dir_path}")
        
        return True
    
    except Exception as e:
        print(f"  ❌ Directory test failed: {e}")
        return False


def test_simple_generation():
    """Test simple speech generation (no recording)."""
    print("\n🧪 Testing speech generation...")
    
    try:
        from ollama_client import OllamaClient
        from config import OLLAMA_MODEL
        
        print(f"  🔄 Generating test speech with {OLLAMA_MODEL}...")
        print("  ⏳ This may take 10-30 seconds...")
        
        client = OllamaClient()
        test_speech = client.generate_test_speech()
        
        word_count = len(test_speech.split())
        
        if word_count > 50:
            print(f"  ✅ Successfully generated test speech")
            print(f"  📊 Word count: {word_count}")
            print(f"  📝 Preview: {test_speech[:100]}...")
            return True
        else:
            print(f"  ⚠️  Generated speech seems too short: {word_count} words")
            return False
    
    except Exception as e:
        print(f"  ❌ Generation test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_all_tests():
    """Run all tests and report results."""
    print("\n" + "="*60)
    print("🧪 TESTING PERSONALIZED SPEECH GENERATOR INSTALLATION")
    print("="*60)
    
    tests = [
        ("Python Imports", test_imports),
        ("Project Modules", test_project_modules),
        ("Ollama Connection", test_ollama_connection),
        ("Audio Devices", test_audio_devices),
        ("Directories", test_directories),
        ("Speech Generation", test_simple_generation)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ Unexpected error in {test_name}: {e}")
            results.append((test_name, False))
    
    # Print summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status}: {test_name}")
    
    print(f"\n📈 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready to use.")
        print("\n💡 Next steps:")
        print("   1. Run: python main.py 'Your Name' 'Topic' --duration 5")
        print("   2. Or try examples: python examples.py new")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        print("\n💡 Common solutions:")
        print("   • Install missing packages: pip install -r requirements.txt")
        print("   • Start Ollama server: ollama serve")
        print("   • Pull required model: ollama pull llama2")
        print("   • Check microphone permissions in system settings")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
