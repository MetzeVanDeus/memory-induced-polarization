import json, os, platform, sys
from importlib.metadata import version
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))


def save(name, data):
    data = dict(environment=dict(python=platform.python_version(),
                                 **{p: version(p) for p in ("numpy", "scipy", "numba", "python-flint")}), **data)
    path = os.path.join(ROOT, "results", name)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1)
    print("wrote results/" + name)


def load(name):
    with open(os.path.join(ROOT, "results", name), encoding="utf-8") as f:
        return json.load(f)
