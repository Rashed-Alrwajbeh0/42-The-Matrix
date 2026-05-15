import importlib


modules = {"pandas": "Data manipulation ready",
           "matplotlib": "Visualization ready",
           "numpy": "Numerical computation ready",
           "requests": "Network access ready"}
versions: list[str] = []


def dependencies() -> bool:
    for i, j in modules.items():
        try:
            module = importlib.import_module(i)
            versions.append(module.__version__)
        except ImportError:
            return False
    return True


if dependencies():
    import numpy as np
    import matplotlib.pyplot as mp
    import pandas as pd
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    version = 0
    for i, j in modules.items():
        print(f"[OK] {i} ({versions[version]}) - {j}")
        version += 1
    print("\nAnalyzing Matrix data...")
    print("Processing 1000 data points...")
    x = np.random.randint(0, 100, 1000)
    y = np.random.randint(0, 100, 1000)
    print("Generating visualization...\n")
    MyDataFrame = pd.DataFrame({"x": x, "y": y})
    mp.plot(x, y, "o")
    image = "matrix_analysis.png"
    mp.savefig(image)
    print("Analysis complete!")
    print(f"Results saved to: {image}")
else:
    print("missing dependencies and installation"
          " instructions for pip and Poetry")
