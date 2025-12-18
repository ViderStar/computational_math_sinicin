import os

DEFAULT_EPS = float(os.getenv("DEFAULT_EPS", "1e-9"))
MAX_ITER = int(os.getenv("MAX_ITER", "100000"))
FLOAT_FMT = os.getenv("FLOAT_FMT", "{:.10g}")

