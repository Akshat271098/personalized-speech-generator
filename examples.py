"""
Example script demonstrating basic usage of the Personalized Speech Generator.
This script shows how to use the system programmatically rather than via CLI.
"""

from speech_generator import SpeechGenerator
from user_profile import UserProfileManager


def example_new_user():
    """Example: Generate speech for a new user."""
    print("\n" + "="*60)
    print("EXAMPLE 1: New User - Full Analysis Workflow")
    print("="*60)
    
    generator = SpeechGenerator()
    
    # Generate a personalized speech for a new user
    # This will trigger the full analysis workflow
    speech = generator.run(
        username="demo_user",
        topic="The Future of Artificial Intelligence",
        duration_minutes=3,
        force_reanalysis=False
    )
    
    print("\n✅ Generated speech preview (first 200 chars):")
    print(speech[:200] + "...")


def example_existing_user():
    """Example: Quick generation for existing user."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Existing User - Quick Generation")
    print("="*60)
    
    # Check if demo user exists
    profile_manager = UserProfileManager()
    
    if not profile_manager.user_exists("demo_user"):
        print("⚠️  Demo user doesn't exist. Run example_new_user() first.")
        return
    
    generator = SpeechGenerator()
    
    # Generate speech using existing profile (much faster)
    speech = generator.run(
        username="demo_user",
        topic="Machine Learning in Healthcare",
        duration_minutes=2,
        force_reanalysis=False
    )
    
    print("\n✅ Generated speech preview (first 200 chars):")
    print(speech[:200] + "...")


def example_profile_management():
    """Example: Managing user profiles."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Profile Management")
    print("="*60)
    
    profile_manager = UserProfileManager()
    
    # List all users
    print("\n📋 All registered users:")
    users = profile_manager.list_all_users()
    for user in users:
        print(f"  • {user}")
    
    # Show detailed profile
    if users:
        username = users[0]
        print(f"\n👤 Detailed profile for: {username}")
        summary = profile_manager.get_profile_summary(username)
        print(summary)
        
        # Get profile formatted for speech generation
        print(f"\n🎯 Profile for LLM (formatted):")
        llm_profile = profile_manager.get_profile_for_speech_generation(username)
        for key, value in llm_profile.items():
            print(f"  {key}: {value}")


def example_custom_components():
    """Example: Using individual components directly."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Using Components Directly")
    print("="*60)
    
    from ollama_client import OllamaClient
    from voice_analyzer import VoiceAnalyzer
    from pathlib import Path
    
    # 1. Generate test speech
    print("\n1️⃣ Generating test speech with Ollama...")
    ollama = OllamaClient()
    test_speech = ollama.generate_test_speech()
    print(f"✅ Generated {len(test_speech.split())} words")
    
    # 2. Analyze text (without audio)
    print("\n2️⃣ Analyzing text characteristics...")
    analyzer = VoiceAnalyzer()
    
    word_count = analyzer.count_words(test_speech)
    vocab_level = analyzer.analyze_vocabulary(test_speech)
    avg_sent_len = analyzer.calculate_avg_sentence_length(test_speech)
    speech_style = analyzer.determine_speech_style(test_speech)
    
    print(f"  Word count: {word_count}")
    print(f"  Vocabulary: {vocab_level}")
    print(f"  Avg sentence length: {avg_sent_len:.1f} words")
    print(f"  Speech style: {speech_style}")
    
    # 3. Generate personalized speech
    print("\n3️⃣ Generating personalized speech...")
    profile = {
        'words_per_minute': 150,
        'vocabulary_level': vocab_level,
        'avg_sentence_length': avg_sent_len,
        'speech_style': speech_style
    }
    
    personalized = ollama.generate_personalized_speech(
        topic="Innovation in Technology",
        duration_minutes=2,
        user_profile=profile
    )
    
    print(f"✅ Generated {len(personalized.split())} words")
    print(f"\nPreview: {personalized[:150]}...")


def example_batch_generation():
    """Example: Generate multiple speeches at once."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Batch Speech Generation")
    print("="*60)
    
    generator = SpeechGenerator()
    profile_manager = UserProfileManager()
    
    # Check if user exists
    if not profile_manager.user_exists("demo_user"):
        print("⚠️  Demo user doesn't exist. Run example_new_user() first.")
        return
    
    topics = [
        "Climate Change Solutions",
        "Digital Privacy Rights",
        "Remote Work Best Practices"
    ]
    
    print(f"\n📝 Generating {len(topics)} speeches...")
    
    speeches = {}
    for i, topic in enumerate(topics, 1):
        print(f"\n[{i}/{len(topics)}] Generating: {topic}")
        speech = generator.run(
            username="demo_user",
            topic=topic,
            duration_minutes=2,
            force_reanalysis=False
        )
        speeches[topic] = speech
        print(f"  ✅ Generated {len(speech.split())} words")
    
    print("\n🎉 Batch generation complete!")
    print(f"📊 Total speeches: {len(speeches)}")
    print(f"📊 Total words: {sum(len(s.split()) for s in speeches.values())}")


def example_save_to_files():
    """Example: Save speeches to files."""
    print("\n" + "="*60)
    print("EXAMPLE 6: Saving Speeches to Files")
    print("="*60)
    
    from pathlib import Path
    
    generator = SpeechGenerator()
    profile_manager = UserProfileManager()
    
    if not profile_manager.user_exists("demo_user"):
        print("⚠️  Demo user doesn't exist. Run example_new_user() first.")
        return
    
    # Create output directory
    output_dir = Path("example_speeches")
    output_dir.mkdir(exist_ok=True)
    
    # Generate and save speech
    topic = "Sustainable Technology"
    print(f"\n📝 Generating speech: {topic}")
    
    speech = generator.run(
        username="demo_user",
        topic=topic,
        duration_minutes=3,
        force_reanalysis=False
    )
    
    # Save to file
    filename = topic.replace(" ", "_").lower() + ".txt"
    filepath = output_dir / filename
    
    with open(filepath, 'w') as f:
        f.write(f"Speech: {topic}\n")
        f.write(f"User: demo_user\n")
        f.write(f"Duration: 3 minutes\n")
        f.write("="*60 + "\n\n")
        f.write(speech)
    
    print(f"💾 Saved to: {filepath}")
    print(f"📊 File size: {filepath.stat().st_size} bytes")


def run_all_examples():
    """Run all examples in sequence."""
    print("\n" + "🚀 "*30)
    print("RUNNING ALL EXAMPLES")
    print("🚀 "*30)
    
    examples = [
        ("New User Workflow", example_new_user),
        ("Existing User Workflow", example_existing_user),
        ("Profile Management", example_profile_management),
        ("Custom Components", example_custom_components),
        ("Batch Generation", example_batch_generation),
        ("Save to Files", example_save_to_files)
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        try:
            print(f"\n{'='*60}")
            print(f"Example {i}/{len(examples)}: {name}")
            print('='*60)
            func()
        except Exception as e:
            print(f"\n❌ Error in {name}: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "✅ "*30)
    print("ALL EXAMPLES COMPLETE")
    print("✅ "*30)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        example_name = sys.argv[1]
        examples = {
            'new': example_new_user,
            'existing': example_existing_user,
            'profile': example_profile_management,
            'components': example_custom_components,
            'batch': example_batch_generation,
            'save': example_save_to_files,
            'all': run_all_examples
        }
        
        if example_name in examples:
            examples[example_name]()
        else:
            print(f"Unknown example: {example_name}")
            print(f"Available: {', '.join(examples.keys())}")
    else:
        print("\nUsage: python examples.py [example_name]")
        print("\nAvailable examples:")
        print("  new        - New user workflow")
        print("  existing   - Existing user workflow")
        print("  profile    - Profile management")
        print("  components - Using components directly")
        print("  batch      - Batch generation")
        print("  save       - Save to files")
        print("  all        - Run all examples")
        print("\nExample: python examples.py new")
