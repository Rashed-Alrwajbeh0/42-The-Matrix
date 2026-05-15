import site
import sys
import os
if sys.prefix != sys.base_prefix:
    print("\nMATRIX STATUS: Welcome to the construct\n")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")
    print("\nSUCCESS: You’re in an isolated environment!\n"
          "Safe to install packages without affecting the global system.")
    print("\nPackage installation path:")
    print(site.getsitepackages()[1])
else:
    print("\nMATRIX STATUS: You’re still plugged in\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print("\nWARNING: You’re in the global environment!")
    print("The machines can see everything you install.")
    print("\nTo enter the construct, run:"
          "\npython -m venv matrix_env"
          "\nsource matrix_env/bin/activate # On Unix"
          "\nmatrix_env\\Scripts\\activate # On Windows"
          "\n\nThen run this program again.")
