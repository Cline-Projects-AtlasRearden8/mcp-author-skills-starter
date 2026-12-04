"""MCP Author Skills Starter Server.

Configurable OpenAI-compatible endpoints (Ollama included).
Provides prompt optimization, document formatting assistant,
research shortcutter, and KDP metadata groomer functionalities.
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="MCP Author Skills Starter", version="0.1.0")

# CORS - allow all for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Models ───────────────────────────────────────────────────────────────

class PromptOptimizeRequest(BaseModel):
    prompt: str = Field(..., description="The prompt to optimize")
    model: str = Field("openai", description="Target model: openai or ollama")


class PromptOptimizeResponse(BaseModel):
    optimized_prompt: str
    model_used: str
    tips: list[str]


class KDPMetadataRequest(BaseModel):
    title: str = Field(..., description="Book title")
    author: str = Field(..., description="Author name")
    genre: str = Field(..., description="Genre/category")
    description: Optional[str] = Field(None, description="Optional existing description")


class KDPMetadataResponse(BaseModel):
    description: str
    categories: list[str]
    keywords: list[str]


class ResearchRequest(BaseModel):
    topic: str = Field(..., description="Research topic")
    key_points: Optional[list[str]] = Field(None, description="Existing key points")


class ResearchResponse(BaseModel):
    outline: list[str]
    suggested_research: list[str]


# ─── Routes ───────────────────────────────────────────────────────────────

@app.get("/health", include_in_schema=False)
async def health():
    return {"status": "ok", "service": "mcp-author-skills"}


@app.post("/api/v1/prompt/optimize", response_model=PromptOptimizeResponse)
async def optimize_prompt(req: PromptOptimizeRequest):
    """Optimize a prompt for the target model."""
    # Simple optimization: add clarity and structure tags
    optimized = req.prompt.strip()
    if not optimized.endswith("."):
        optimized += "."
    tips = [
        "Start with clear instructions",
        "Specify output format (bullet points, paragraph, etc.)",
        "Include target audience and tone",
    ]
    return PromptOptimizeResponse(
        optimized_prompt=optimized,
        model_used=req.model,
        tips=tips,
    )


@app.post("/api/v1/kdp/metadata", response_model=KDPMetadataResponse)
async def groom_kdp_metadata(req: KDPMetadataRequest):
    """Generate KDP-optimized metadata from book basics."""
    if not req.title.strip():
        raise HTTPException(status_code=400, detail="Title is required")
    if not req.author.strip():
        raise HTTPException(status_code=400, detail="Author is required")

    # Generate a basic description
    desc = req.description or f"{req.title} by {req.author} is a {req.genre} guide exploring practical applications of AI for beginners and intermediate readers."

    # Generate categories and keywords
    categories = [
        "Computers and Technology",
        "Education and Teaching",
        "Self-Help",
    ]
    keywords = [
        "AI",
        "artificial intelligence",
        "beginner guide",
        "machine learning",
        req.genre.lower(),
    ]

    return KDPMetadataResponse(
        description=desc,
        categories=categories,
        keywords=[k for k in keywords if k],
    )


@app.post("/api/v1/research/shortcut", response_model=ResearchResponse)
async def research_shortcut(req: ResearchRequest):
    """Generate an outline and research suggestions for a topic."""
    if not req.topic.strip():
        raise HTTPException(status_code=400, detail="Topic is required")

    # Generate a basic outline based on topic
    outline = [
        f"Introduction: Understanding {req.topic}",
        "Key concepts and fundamentals",
        "Practical applications and use cases",
        "Common pitfalls to avoid",
        "Conclusion and next steps",
    ]

    # Generate suggested research angles
    research = [
        f"Latest developments in {req.topic} as of 2024",
        "Key researchers and organizations in the field",
        "Case studies of real-world implementations",
        "Resource list: tools, books, and courses",
    ]

    return ResearchResponse(outline=outline, suggested_research=research)


# ─── Main ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8000"))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)