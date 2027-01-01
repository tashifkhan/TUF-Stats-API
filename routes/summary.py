from fastapi import APIRouter

from models.canonical import make_envelope
from services import canonical_mapper


router = APIRouter(tags=["Canonical"])


@router.get("/{username}")
async def get_summary(username: str):
    return make_envelope(username, await canonical_mapper.build_summary(username))
