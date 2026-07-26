"""
Simple launcher script for the Voice Assistant GUI Application
"""

if __name__ == "__main__":
    try:
        from voice_assistant_app import main
        main()
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("\nPlease make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
        input("\nPress Enter to exit...")
    except Exception as e:
        print(f"Error starting application: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")

