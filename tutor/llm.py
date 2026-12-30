"""A thin wrapper around any OpenAI-compatible chat API.

Every LLM call in this project goes through `chat()`. Keeping it in one place means
that later we can log cost/latency, cache answers or swap providers in one line.
"""

from __future__ import annotations

import time
from openai import APIConnectionError, APITimeoutError, RateLimitError

from tutor import config

_client = None
LOG = []


def get_client():
    """Create the API client once and reuse it."""
    global _client
    if _client is None:
        from openai import OpenAI

        if not config.LLM_API_KEY and "localhost" not in config.LLM_BASE_URL:
            raise RuntimeError(
                "LLM_API_KEY is not set. Copy .env.example to .env and fill it in "
                "(see setup/setup_guide.md)."
            )
        _client = OpenAI(base_url=config.LLM_BASE_URL, api_key=config.LLM_API_KEY or "ollama",
                         timeout=120)   # seconds: the default is 10 minutes
    return _client


def chat(messages: list[dict], model: str | None = None, temperature: float = 0.0,
         max_tokens: int = 800, retries: int = 3) -> str:
    """Send a list of chat messages and return the assistant's reply as a string.

    messages: e.g. [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]
    """
    # TODO (Task 0, Level 1)
    # 1. client = get_client()
    # 2. call client.chat.completions.create(model=..., messages=..., temperature=..., max_tokens=...)
    # 3. return the text of the reply: response.choices[0].message.content (use "" if it is None)
    # Bonus: free tiers sometimes refuse with a "rate limit" error. Wrap the call in a loop that
    #        retries `retries` times, waiting a few seconds (time.sleep) between attempts.
    model = model or config.LLM_MODEL
    if not model:
        
        raise RuntimeError("LLM_MODEL is not set in your .env")
    client = get_client()
    for attempt in range(retries):

        try:
            start_time = time.perf_counter()
            response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens
        )
            latency = time.perf_counter() - start_time
            usage = getattr(response, "usage", None)
            prompt_tokens = usage.prompt_tokens if usage else 0
            completion_tokens = usage.completion_tokens if usage else 0 

            LOG.append({
                "model": model,
                "latency": latency,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens
            })

            return response.choices[0].message.content or ""

        except (APIConnectionError, APITimeoutError, RateLimitError):
            if attempt == retries - 1:
                raise

            wait_time = 5 * (2 ** attempt)
            print(f"API request failed. Retrying in {wait_time} seconds...")
            time.sleep(wait_time)

def summary():
    if not LOG:
        print("No API calls logged yet.")
        return

    total_calls = len(LOG)

    avg_latency = sum(item["latency"] for item in LOG) / total_calls

    total_prompt_tokens = sum(item["prompt_tokens"] for item in LOG)

    total_completion_tokens = sum(item["completion_tokens"] for item in LOG)

    print(f"Total calls: {total_calls}")
    print(f"Average latency: {avg_latency:.2f} seconds")
    print(f"Total prompt tokens: {total_prompt_tokens}")
    print(f"Total completion tokens: {total_completion_tokens}")
    print(f"Total tokens: {total_prompt_tokens + total_completion_tokens}")


def ask(question: str, system: str = "You are a helpful tutor for data structures and algorithms.") -> str:
    """Convenience: one question in, one answer out."""
    return chat([{"role": "system", "content": system}, {"role": "user", "content": question}])
