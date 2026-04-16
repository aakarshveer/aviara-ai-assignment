import logging

logger = logging.getLogger(__name__)

def classify_intent(message: str) -> dict:
    """
    Analyzes the incoming message to determine the lead's intent.
    In a full production environment, this would trigger an LLM prompt (e.g., OpenAI/Gemini).
    Here, we utilize a robust rule-based mock engine to ensure fast, deterministic testing.
    
    Args:
        message (str): The message payload from the lead.
        
    Returns:
        dict: Containing the intent category and a calculated confidence score.
    """
    logger.info("Classifying intent for incoming message.")
    
    normalized_message = message.lower()
    
    # Define keywords for specific intents
    sales_keywords = ["pricing", "cost", "buy", "purchase", "interested", "demo", "services"]
    support_keywords = ["broken", "help", "issue", "bug", "not working", "support"]
    partnership_keywords = ["partner", "collaborate", "integrate", "vendor"]
    
    # Calculate match frequency
    sales_matches = sum(1 for word in sales_keywords if word in normalized_message)
    support_matches = sum(1 for word in support_keywords if word in normalized_message)
    partnership_matches = sum(1 for word in partnership_keywords if word in normalized_message)
    
    # Determine the highest match
    if sales_matches > support_matches and sales_matches > partnership_matches:
        # Confidence increases slightly with more matching keywords (max 0.98)
        confidence = min(0.85 + (sales_matches * 0.03), 0.98)
        return {"intent": "sales_enquiry", "confidence": round(confidence, 2)}
        
    elif support_matches > sales_matches and support_matches > partnership_matches:
        confidence = min(0.88 + (support_matches * 0.02), 0.99)
        return {"intent": "technical_support", "confidence": round(confidence, 2)}
        
    elif partnership_matches > 0:
        return {"intent": "partnership", "confidence": 0.90}
        
    # Fallback for ambiguous or empty queries
    return {"intent": "general_enquiry", "confidence": 0.65}