from pydantic import BaseModel, EmailStr, Field

class LeadInput(BaseModel):
    """Schema for incoming lead data enrichment request."""
    name: str = Field(..., description="Full name of the lead")
    email: EmailStr = Field(..., description="Valid email address of the lead")
    company: str = Field(..., description="Name of the company")

class EnrichmentOutput(BaseModel):
    """Schema for outgoing enriched data."""
    linkedin_url: str = Field(..., description="LinkedIn profile URL of the company/lead")
    company_size: str = Field(..., description="Estimated size of the company")
    industry: str = Field(..., description="Primary industry of the company")

class ClassifyInput(BaseModel):
    """Schema for incoming intent classification request."""
    message: str = Field(..., description="The raw message or query from the lead", min_length=2)

class ClassifyOutput(BaseModel):
    """Schema for outgoing classified intent."""
    intent: str = Field(..., description="The classified intent category")
    confidence: float = Field(..., description="Confidence score of the classification (0.0 to 1.0)")