# MCP Author Skills Starter Template

GitHub-publishable MCP server starter template for authors with skills: prompt optimization, document formatting assistant, research shortcutter, and KDP metadata groomer.

Configurable OpenAI-compatible endpoints (Ollama included).

## Quick Start

Copy-paste these commands to get running locally:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the MCP server
python run_server.py

# 3. Test the health endpoint
curl http://localhost:8000/health

# 4. Test prompt optimization
curl -X POST http://localhost:8000/api/v1/prompt/optimize \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Write a chapter about AI for beginners", "model": "ollama"}'

# 5. Test KDP metadata grooming
curl -X POST http://localhost:8000/api/v1/kdp/metadata \
  -H "Content-Type: application/json" \
  -d '{"title": "The Massive AI Manual", "author": "Dylan Asdale", "genre": "AI education"}'
```

## Features

- **Prompt Optimization**: Optimize prompts across OpenAI-compatible endpoints including Ollama
- **Document Formatting Assistant**: Format manuscripts for KDP submission
- **Research Shortcutter**: Quick research and outline generation
- **KDP Metadata Groomer**: Generate optimized KDP metadata (description, categories, keywords)
- **Local-First Privacy**: Run with Ollama locally, no data leaves your machine
- **OpenAI-Compatible Endpoints**: Works with both OpenAI API and local Ollama

## Who This Is For

Beginner and part-time authors who are non-technical, time-constrained, and want to publish on KDP using AI tools. Specifically: nurses, retirees, and hobbyists who have domain expertise but no publishing pipeline. Inspired by Dylan Asdale, a registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026).

## Copyright

Copyright (c) 2026 Asdale Dynamics, LLC