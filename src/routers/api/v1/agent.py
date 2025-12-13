from fastapi import APIRouter

"""
This router implements agent chat
"""

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"

router = APIRouter(prefix="/agent", tags=["healthcheck"])


@router.get('/chat', status_code=200)
async def chat():
    # logger.info("Inside Router: /healthcheck")
    return 'success'
