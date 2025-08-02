# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need

import random
import string
import re

def generate_short_code(length=6):
    """Generate a random alphanumeric short code."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))

def is_valid_url(url):
    """Simple URL validation using regex."""
    pattern = re.compile(
        r'^(https?|ftp):\/\/'  # http:// or https://
        r'(([A-Z0-9][A-Z0-9_-]*)(\.[A-Z0-9][A-Z0-9_-]*)+)'  # domain
        r'(:\d+)?'  # optional port
        r'(\/\S*)?$', re.IGNORECASE  # path
    )
    return re.match(pattern, url) is not None
