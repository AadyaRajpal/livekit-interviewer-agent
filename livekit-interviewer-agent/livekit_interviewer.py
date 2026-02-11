#!/usr/bin/env python3
"""
LiveKit Interview Practice Agent
A voice-powered AI interviewer using Cerebras LLM and LiveKit
"""

import os
import json
import requests
from typing import Optional
from bs4 import BeautifulSoup
import pdfplumber
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    RunContext,
    WorkerOptions,
    cli,
    ChatContext,
)
from livekit.plugins import deepgram, openai, silero
from cerebras.cloud.sdk import Cerebras

# ==================== Configuration ====================
# Set your API keys here or via environment variables
LIVEKIT_API_KEY = os.environ.get("LIVEKIT_API_KEY", "")
LIVEKIT_API_SECRET = os.environ.get("LIVEKIT_API_SECRET", "")
LIVEKIT_URL = os.environ.get("LIVEKIT_URL", "")
CEREBRAS_API_KEY = os.environ.get("CEREBRAS_API_KEY", "")
DEEPGRAM_API_KEY = os.environ.get("DEEPGRAM_API_KEY", "")

# Validate API keys
if not all([LIVEKIT_API_KEY, LIVEKIT_API_SECRET, LIVEKIT_URL, CEREBRAS_API_KEY, DEEPGRAM_API_KEY]):
    print("⚠️  Warning: Some API keys are missing!")
    print("Please set the following environment variables:")
    print("  - LIVEKIT_API_KEY")
    print("  - LIVEKIT_API_SECRET")
    print("  - LIVEKIT_URL")
    print("  - CEREBRAS_API_KEY")
    print("  - DEEPGRAM_API_KEY")


# ==================== Job Details Extraction ====================
def process_link(url: str, use_pdf: bool = False) -> dict:
    """
    Extract job details from a URL or PDF and structure them using Cerebras LLM.
    
    Args:
        url: The URL to fetch job details from
        use_pdf: Whether to extract from PDF (True) or HTML (False)
    
    Returns:
        A dictionary containing structured job details
    """
    try:
        # Fetch the content
        if use_pdf:
            response = requests.get(url)
            with open("temp_job.pdf", "wb") as f:
                f.write(response.content)
            
            with pdfplumber.open("temp_job.pdf") as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text()
            
            os.remove("temp_job.pdf")
        else:
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            text = soup.get_text(separator='\n', strip=True)
        
        # Use Cerebras to structure the job details
        client = Cerebras(api_key=CEREBRAS_API_KEY)
        
        completion = client.chat.completions.create(
            model="llama3.3-70b",
            messages=[
                {
                    "role": "system",
                    "content": "Extract job details from the following text and return as JSON with keys: title, company, requirements, responsibilities, skills."
                },
                {
                    "role": "user",
                    "content": text[:4000]  # Limit text length
                }
            ],
            response_format={
                "type": "json_object"
            },
            temperature=0.3
        )
        
        job_details = json.loads(completion.choices[0].message.content)
        return job_details
    
    except Exception as e:
        print(f"Error processing link: {e}")
        return {
            "title": "Unknown Position",
            "company": "Unknown Company",
            "requirements": "No requirements specified",
            "responsibilities": "No responsibilities specified",
            "skills": "No skills specified"
        }


# ==================== Interview Assistant Agent ====================
class InterviewAssistant(Agent):
    """Voice assistant that conducts mock interviews"""
    
    def __init__(self, chat_ctx: ChatContext, job_details: Optional[dict] = None) -> None:
        # Create instructions based on job details
        instructions = "You are a professional interviewer conducting a mock interview. "
        
        if job_details:
            instructions += f"""
You are interviewing for the position of {job_details.get('title', 'Unknown')} 
at {job_details.get('company', 'a company')}. 

Key requirements: {job_details.get('requirements', 'Not specified')}
Key responsibilities: {job_details.get('responsibilities', 'Not specified')}
Required skills: {job_details.get('skills', 'Not specified')}

Ask relevant questions based on these details. Provide constructive feedback.
Be professional but friendly. Keep responses concise and natural.
"""
        else:
            instructions += """
Conduct a general technical interview. Ask about experience, skills, 
problem-solving abilities, and past projects. Provide constructive feedback.
Be professional but friendly. Keep responses concise and natural.
"""
        
        super().__init__(chat_ctx=chat_ctx, instructions=instructions)


# ==================== Entry Point Function ====================
async def entrypoint(ctx: JobContext):
    """
    Main entry point for the LiveKit agent.
    This function is called when a new session starts.
    """
    # Optional: Process job link
    job_details = None
    job_url = os.environ.get("JOB_URL", "")
    
    if job_url:
        print(f"Processing job details from: {job_url}")
        is_pdf = job_url.lower().endswith('.pdf')
        job_details = process_link(job_url, use_pdf=is_pdf)
        print(f"Job details extracted: {job_details.get('title', 'Unknown')}")
    
    # Initialize chat context
    chat_ctx = ChatContext()
    
    # Create agent session with voice pipeline
    async with AgentSession(
        vad=silero.VAD.load(),
        stt=deepgram.STT(model="nova-3"),
        llm=openai.LLM.with_cerebras(
            model="llama3.3-70b",
            temperature=0.7,
        ),
        tts=deepgram.TTS(model="aura-2-thalia-en"),
    ) as session:
        
        # Start the session with our assistant
        await session.start(
            agent=InterviewAssistant(chat_ctx=chat_ctx, job_details=job_details),
            room=ctx.room
        )
        
        # Initial greeting
        greeting = await session.generate_reply(
            instructions="In one sentence, greet the user and tell them you'll conduct a mock interview to help them prepare. Be friendly and professional."
        )
        chat_ctx.add_message(role="assistant", content=greeting)
        await session.speak(greeting)
        
        # Main interview loop
        try:
            while True:
                # Listen for user response
                user_input = await session.listen()
                
                if user_input:
                    chat_ctx.add_message(role="user", content=user_input)
                    
                    # Generate feedback or next question
                    response = await session.generate_reply(
                        instructions="""Based on the user's response, either:
1. Give brief, constructive feedback (1-2 sentences)
2. Ask the next relevant interview question
Be natural and conversational. Don't be overly formal."""
                    )
                    
                    chat_ctx.add_message(role="assistant", content=response)
                    await session.speak(response)
        
        except Exception as e:
            print(f"Error during interview: {e}")


# ==================== Main Function ====================
def main():
    """Run the LiveKit interviewer agent"""
    print("=" * 60)
    print("LiveKit Interview Practice Agent")
    print("=" * 60)
    print()
    print("This agent will conduct a mock interview to help you prepare.")
    print()
    print("Optional: Set JOB_URL environment variable to customize")
    print("the interview based on a specific job posting.")
    print()
    print("Starting agent...")
    print("=" * 60)
    
    # Run the agent using LiveKit CLI
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
            api_key=LIVEKIT_API_KEY,
            api_secret=LIVEKIT_API_SECRET,
            ws_url=LIVEKIT_URL,
        )
    )


if __name__ == "__main__":
    main()
