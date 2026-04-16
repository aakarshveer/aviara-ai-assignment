import logging

# Configure basic logging for production visibility
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_enriched_data(email: str, company: str) -> dict:
    """
    Simulates a call to an external enrichment service (e.g., Clearbit or Apollo).
    Generates deterministic mock data based on the input company and email domain.
    
    Args:
        email (str): The lead's email.
        company (str): The lead's company.
        
    Returns:
        dict: Containing linkedin_url, company_size, and industry.
    """
    logger.info(f"Enriching data for company: {company} with email: {email}")
    
    # Clean the input to ensure reliable matching
    normalized_company = company.strip().lower()
    
    # Mock Database
    mock_database = {
        "acme inc": {
            "linkedin_url": "https://linkedin.com/company/acme-inc",
            "company_size": "500-1000",
            "industry": "Manufacturing"
        },
        "aviara labs": {
            "linkedin_url": "https://linkedin.com/company/aviara-labs",
            "company_size": "11-50",
            "industry": "Artificial Intelligence"
        }
    }
    
    # Default fallback data if company is not found in the mock DB
    default_data = {
        "linkedin_url": f"https://linkedin.com/company/{normalized_company.replace(' ', '-')}",
        "company_size": "1-10",
        "industry": "Technology"
    }
    
    return mock_database.get(normalized_company, default_data)