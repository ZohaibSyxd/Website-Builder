"""
Service layer for the GoCodeo CLI.
"""
from website_builder_cli.services.llm_service import LLMService

# Create singleton instances
llm = LLMService()
