from fastapi import APIRouter, HTTPException
import logging

from models.schemas import LeadInput, EnrichmentOutput, ClassifyInput, ClassifyOutput
from services.enrichment_service import get_enriched_data
from services.classification_service import classify_intent

# Initialize router
router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/enrich", response_model=EnrichmentOutput, status_code=200)
async def enrich_lead(payload: LeadInput):
    """
    Endpoint to enrich lead data. 
    Accepts Name, Email, and Company, and returns augmented business data.
    """
    try:
        enriched_data = get_enriched_data(email=payload.email, company=payload.company)
        return enriched_data
    except Exception as e:
        logger.error(f"Error during enrichment: {str(e)}")
        # Returning a 500 status code per production API standards
        raise HTTPException(status_code=500, detail="Internal server error during data enrichment")

@router.post("/classify", response_model=ClassifyOutput, status_code=200)
async def classify_lead_intent(payload: ClassifyInput):
    """
    Endpoint to classify the intent of a lead based on their message.
    Returns the designated intent string and a confidence probability.
    """
    try:
        classification = classify_intent(message=payload.message)
        return classification
    except Exception as e:
        logger.error(f"Error during intent classification: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during intent classification")