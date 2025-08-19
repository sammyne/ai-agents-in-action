import os
import dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient
import json
from crewai import LLM


class Config:
    def __init__(self):
        dotenv.load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("No API key found. Please check your .env file.")

        base_url = os.getenv("OPENAI_API_BASE_URL")
        if not base_url:
            raise ValueError("No base URL found. Please check your .env file.")

        local_base_url = os.getenv("OPENAI_API_LOCAL_BASE_URL")
        if not base_url:
            raise ValueError("No local base URL found. Please check your .env file.")

        model = os.getenv("OPENAI_MODEL")
        if not model:
            raise ValueError("No model found. Please check your .env file.")

        model_info = os.getenv("OPENAI_MODEL_INFO")
        if model_info:
            model_info = json.loads(model_info)

        self.api_key = api_key
        self.base_url = base_url
        self.local_base_url = local_base_url
        self.model = model
        self.model_info = model_info

    def connect_open_ai(self, *, seed=42, temperature=0) -> OpenAIChatCompletionClient:
        return OpenAIChatCompletionClient(
            api_key=self.api_key,
            base_url=self.base_url,
            model=self.model,
            model_info=self.model_info,
            seed=seed,
            temperature=temperature,
        )
    
    def new_crewai_llm(self) -> LLM:
        print("base-url", self.base_url)
        return LLM(model=self.model, api_key=self.api_key, base_url=self.base_url)
    
    def new_crewai_embeder(self):
        print("api-key:",self.api_key)
        return dict(
            provider="openai",
            config=dict(
                model=self.model,
                api_key=self.api_key,
                api_base=self.base_url
            ),
        )
