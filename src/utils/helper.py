import math
import re
import time
import unicodedata
import uuid
from functools import wraps
from pathlib import Path
from typing import Callable

from app.constants.constants import IMAGES, VIDEO, AUDIO, ARCHIVE, DOCUMENT, TEXT
from app.lib.context_store import get_user_info
from app.utils.logger import logger

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"


def get_file_category(content_type):
    logger.debug(f"function get_file_category called with args {locals()}")
    if content_type.lower() in IMAGES.values():
        category = "image"
    elif content_type.lower() in VIDEO.values():
        category = "video"
    elif content_type.lower() in AUDIO.values():
        category = "audio"
    elif content_type.lower() in ARCHIVE.values():
        category = "archive"
    elif content_type.lower() in DOCUMENT.values():
        category = "document"
    elif content_type.lower() in TEXT.values():
        category = "text"
    else:
        category = Path(content_type).stem or 'Unknown'

    logger.info(f"File category: {category}")
    return category


def slugify_filename(filename: str, ensure_unique: bool = False) -> str:
    path = Path(filename)
    name = path.stem
    ext = path.suffix

    # Normalize and clean the filename
    name = unicodedata.normalize("NFKD", name)
    name = name.encode("ascii", "ignore").decode("ascii")
    name = re.sub(r"[^\w\s-]", "", name).strip().lower()
    slug = re.sub(r"[\s_-]+", "-", name)

    if ensure_unique:
        slug += f"-{uuid.uuid4().hex[:8]}"

    return f"{slug}{ext}"


def time_it(func: Callable):
    """Decorator to measure the function execution time"""

    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()  # Start timer
        result = await func(*args, **kwargs)
        logger.info(f"The function {func.__name__} took {(time.time() - start_time):.4f} seconds")
        return result

    return wrapper


def get_page_info(page, page_size, total_count):
    return {
        "total": total_count,
        "page": page,
        "page_size": page_size,
        "total_pages": math.ceil(total_count / (page_size or 1))
    }


def parse_request_data(request):
    """Parse request data from multiple sources: query args, form data, and JSON body.
    
    Consolidates parameters from all sources into a single dictionary.
    Useful for flexible webhook/API endpoints that may receive data in various formats.
    """
    params = {}
    
    # Parse query parameters
    if hasattr(request, 'args'):
        params.update(request.args.to_dict())
    
    # Parse form data
    if hasattr(request, 'form'):
        try:
            form_data = request.form.to_dict()
            params.update(form_data)
        except Exception:
            pass
    
    # Parse JSON body
    try:
        json_data = request.get_json()
        if isinstance(json_data, dict):
            params.update(json_data)
    except Exception:
        # Just ignore if request doesn't have json payload
        pass
    
    logger.info(f"Request Data Parsed: {params}")
    return params


def get_account_id():
    user_info = get_user_info()
    if user_info and isinstance(user_info, dict):
        return str(user_info.get('accountId'))

    return None
