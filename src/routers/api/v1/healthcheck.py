from fastapi import APIRouter

from src.utils.logger import logger

"""
This router implements health checks
"""

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"

router = APIRouter(prefix="/healthcheck", tags=["healthcheck"])


@router.head('', status_code=200)
@router.get('', status_code=200)
async def healthcheck():
    logger.info("Inside Router: /healthcheck")
    return 'success'
