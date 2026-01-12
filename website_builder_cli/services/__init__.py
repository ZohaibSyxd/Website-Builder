# Copyright (c) 2026 Zohaib Syed <zohaibasim20@gmail.com>
# All rights reserved.

"""
Service layer for the Website Builder CLI.
"""
from website_builder_cli.services.llm_service import LLMService

# Create singleton instances
llm = LLMService()
