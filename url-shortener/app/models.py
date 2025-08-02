# TODO: Implement your data models here
# Consider what data structures you'll need for:
# - Storing URL mappings
# - Tracking click counts
# - Managing URL metadata

from datetime import datetime

# In-memory database
URL_DB = {}

class URLRecord:
    def __init__(self, original_url, short_code):
        self.original_url = original_url
        self.short_code = short_code
        self.created_at = datetime.utcnow()
        self.clicks = 0

    def to_dict(self):
        return {
            "url": self.original_url,
            "short_code": self.short_code,
            "clicks": self.clicks,
            "created_at": self.created_at.isoformat()
        }


# ---------------- app/utils.py ----------------
import random
import string
import re

CODE_LENGTH = 6

# Generate random 6-character alphanumeric code
def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=CODE_LENGTH))

# Validate URL using a regex pattern
def is_valid_url(url):
    pattern = re.compile(
        r'^(https?://)'  # http:// or https://
        r'([\w.-]+)'     # domain name
        r'([:/#?=&%.\w-]*)$',  # optional path, query params
        re.IGNORECASE
    )
    return re.match(pattern, url) is not None