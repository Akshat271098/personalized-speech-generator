"""Main entry point for the Personalized Speech Generator."""
import sys
import argparse
from pathlib import Path
from speech_generator import SpeechGenerator
from user_profile import UserProfileManager


def main():
    """Main function to run the personalized speech generator."""
    parser = argparse.ArgumentParser(
        description='Personalized Speech Generator - Generate speeches tailored to your speaking style'
    )
    
    parser.add_argument(
        'username',
        type=str,
        help='Your name (used to store/retrieve your speech profile)'
    )
    
    parser.add_argument(
        'topic',
        type=str,
        help='The topic for your speech'
    )
    
    parser.add_argument(
        '--duration',
        '-d',
        type=int,
        default=5,
        help='Desired speech duration in minutes (default: 5)'
    )
    
    parser.add_argument(
        '--reanalyze',
        '-r',
        action='store_true',
        help='Force re-analysis even if user profile exists'
    )
    
    parser.add_argument(
        '--list-users',
        '-l',
        action='store_true',
        help='List all users with saved profiles'
    )
    
    parser.add_argument(
        '--show-profile',
        '-s',
        action='store_true',
        help='Show profile for specified user'
    )
    
    parser.add_argument(
        '--output',
        '-o',
        type=str,
        help='Output file to save the generated speech'
    )
    
    args = parser.parse_args()
    
    # Handle list users command
    if args.list_users:
        profile_manager = UserProfileManager()
        users = profile_manager.list_all_users()
        if users:
            print("\n📋 Registered Users:")
            print("="*40)
            for user in users:
                print(f"  • {user}")
            print("="*40)
        else:
            print("\n📋 No users registered yet.")
        return
    
    # Handle show profile command
    if args.show_profile:
        profile_manager = UserProfileManager()
        summary = profile_manager.get_profile_summary(args.username)
        if summary:
            print(summary)
        else:
            print(f"\n❌ No profile found for user: {args.username}")
        return
    
    # Validate inputs
    if args.duration < 1 or args.duration > 60:
        print("❌ Error: Duration must be between 1 and 60 minutes")
        sys.exit(1)
    
    try:
        # Initialize speech generator
        generator = SpeechGenerator()
        
        # Generate personalized speech
        speech = generator.run(
            username=args.username,
            topic=args.topic,
            duration_minutes=args.duration,
            force_reanalysis=args.reanalyze
        )
        
        # Display the generated speech
        print("\n" + "="*60)
        print("📄 YOUR PERSONALIZED SPEECH")
        print("="*60)
        print(speech)
        print("="*60)
        
        # Save to file if requested
        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w') as f:
                f.write(f"Personalized Speech for {args.username}\n")
                f.write(f"Topic: {args.topic}\n")
                f.write(f"Duration: {args.duration} minutes\n")
                f.write("="*60 + "\n\n")
                f.write(speech)
            
            print(f"\n💾 Speech saved to: {output_path}")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
        sys.exit(0)
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
