import os
from dotenv import load_dotenv
load_dotenv()
REPLICATE_TOKEN = os.getenv("REPLICATE_TOKEN", "")
REPLICATE_MODEL_VERSION = os.getenv("REPLICATE_MODEL_VERSION", "")
S3_BUCKET = os.getenv("S3_BUCKET", "")
ENHANCE_MODE = os.getenv("ENHANCE_MODE", "dev")  # dev | replicate | selfhost
