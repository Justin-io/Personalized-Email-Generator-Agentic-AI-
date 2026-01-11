from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.models.schemas import GenerateRequest, GenerateResponse, EmailVariant, ProspectProfile
from app.services.research import research_service
from app.services.llm_inference import llm_service

router = APIRouter()

@router.post("/generate", response_model=GenerateResponse)
async def generate_email(request: GenerateRequest):
    # 1. Fetch Profile (Real Research)
    try:
        profile_data = research_service.fetch_profile(str(request.linkedin_url))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to research prospect: {str(e)}")

    # 2. Analyze / Hook
    # Naive extraction of first article or summary for the hook
    recent_activity = ""
    if "articles" in profile_data and profile_data["articles"]:
        recent_activity = profile_data["articles"][0].get("title", "")
    elif "summary" in profile_data:
        recent_activity = profile_data["summary"][:100]

    icebreaker = llm_service.generate_hook(recent_activity)

    # 3. Construct Prompt
    # This is a simplified prompt construction
    prompt = f"""
    Instruction: Write a high-converting cold email based ONLY on the provided product details.
    
    1. PROSPECT (Recipient):
       Name: {profile_data.get('full_name')}
       Role: {profile_data.get('occupation')}
       Company: {(profile_data.get('experiences') or [{'company': 'their company'}])[0].get('company', 'their company')}
       Context/Icebreaker: {icebreaker}
    
    2. SENDER (You):
       Product/Service Name: {request.product_context.product_name}
       Value Proposition: {request.product_context.value_prop}
       
    3. RULES:
       - Do NOT invent new features, roles, or background for the sender that are not in the "Value Proposition".
       - Do NOT say the sender is a "pioneer" or "expert" unless the value prop says so.
       - Connect the Prospect's context (Icebreaker) to the Product's Value Prop naturally.
       - Use the 'Challenger Sale' framework: Teach, Tailor, Take Control.
       - Keep it under 150 words.
    """

    # 4. Inference
    email_body = llm_service.generate_email(prompt, request.adapter_id)

    # 5. Format Response
    # Assuming the LLM returns a full email we parse (or we return the raw string)
    emails = []
    emails.append(EmailVariant(
        subject=f"Question for {profile_data.get('full_name')}",
        body=email_body,
        rationale="Standard approach"
    ))

    # Construct Prospect Profile object for return
    prospect_response = ProspectProfile(
        name=profile_data.get("full_name", "Unknown"),
        role=profile_data.get("occupation", "Unknown"),
        company_description="Extracted description...", # placeholder
        pain_points_inferred=["cost", "efficiency"] # placeholder logic
    )

    return GenerateResponse(
        prospect_data=prospect_response,
        icebreaker=icebreaker,
        emails=emails
    )
