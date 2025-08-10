import sys, platform, importlib

def get_ver(name):
    try:
        m = importlib.import_module(name)
        return getattr(m, "__version__", "unknown")
    except Exception as e:
        return f"NOT INSTALLED ({e})"

print("=== Environment check ===")
print("Python:", platform.python_version(), platform.system(), platform.machine())
packages = ["numpy", "pandas", "torch", "opencv", "mediapipe"]
for pkg in packages:
    print(f"{pkg}:", get_ver(pkg))

try:
    import numpy as np
    A = np.arange(12).reshape(3,4)
    print("\nNumpy matrix A:\n", A)
    print("A @ A.T shape:", (A @ A.T).shape)
except Exception as e:
    print("NumPy test FAILED:", e)

try:
    import torch
    print("\nTorch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("CUDA device count:", torch.cuda.device_count())
        print("Current device name:", torch.cuda.get_device_name(0))
except Exception as e:
    print("PyTorch test FAILED:", e)

print("\n=== End environment check ===")
