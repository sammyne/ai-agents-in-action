from crewai import LLM
from pydantic import BaseModel

import litellm._logging

# litellm._turn_on_debug()
litellm._logging.set_verbose=True

class Dog(BaseModel):
    name: str
    age: int
    breed: str

# https://github.com/crewAIInc/crewAI/issues/2647#issuecomment-2817035431
llm = LLM(
    model="openai/Qwen/Qwen3-30B-A3B-Thinking-2507",
    base_url="https://api.siliconflow.cn/v1",
    api_key="sk-xprditaswxxnqokpslmfsptxpfcamotntadkszqxtatmccki",
    # response_format=Dog,
)

response = llm.call(
    "Analyze the following messages and return the name, age, and breed. "
    "Meet Kona! She is 3 years old and is a black german shepherd."
)
print(response)

# Output:
# Dog(name='Kona', age=3, breed='black german shepherd')
