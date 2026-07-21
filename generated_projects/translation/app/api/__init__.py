from fastapi import APIRouter
from app.services.translation import TranslationService
from app.schemas.translation import TranslationRequest, TranslationResponse

router = APIRouter()

@router.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest):
    service = TranslationService()
    translation = await service.translate(request.text, request.source_lang, request.target_lang)
    return TranslationResponse(translated_text=translation)