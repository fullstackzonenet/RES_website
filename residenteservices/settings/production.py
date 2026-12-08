from .base import *

DEBUG = False

# WhiteNoise compressed storage for fast delivery
STORAGES["staticfiles"]["BACKEND"] = "whitenoise.storage.CompressedStaticFilesStorage"

try:
    from .local import *
except ImportError:
    pass
