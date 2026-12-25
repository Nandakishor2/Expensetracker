import sys

try:
    from . import base as _base
except ImportError:
    from . import Base as _base

base = _base
Base = _base
sys.modules.setdefault("exceptions.base", _base)
sys.modules.setdefault("exceptions.Base", _base)
