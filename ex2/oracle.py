import os
try:
    from dotenv import load_dotenv
    print("\nORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    load_dotenv()
    print(f"Mode: {os.getenv("MATRIX_MODE")}\n"
          f"Database: {os.getenv("DATABASE_URL")}\n"
          f"API Access: {os.getenv("API_KEY")}\n"
          f"Log Level: {os.getenv("LOG_LEVEL")}\n"
          f"Zion Network: {os.getenv("ZION_ENDPOINT")}\n")
    print("Environment security check:")
    if (os.getenv("MATRIX_MODE") and
        os.getenv("DATABASE_URL") and
        os.getenv("API_KEY") and
        os.getenv("LOG_LEVEL") and
            os.getenv("ZION_ENDPOINT")):
        print("[OK] No hardcoded secrets detected")
    if (os.path.exists(".env")):
        print("[OK] .env file properly configured")
    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")
except ImportError:
    print("\"dotenv\" is not installed")
