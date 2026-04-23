"""Shared LLM client. Uses OpenRouter by default; Bedrock if USE_BEDROCK=true."""
import os
import json
from openai import OpenAI

USE_BEDROCK = os.getenv("USE_BEDROCK", "false").lower() == "true"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "anthropic/claude-3.5-sonnet")
BEDROCK_MODEL = os.getenv("BEDROCK_MODEL", "anthropic.claude-3-5-sonnet-20241022-v2:0")

_openrouter_client = None
_bedrock_client = None


def _get_openrouter():
    global _openrouter_client
    if _openrouter_client is None:
        _openrouter_client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY or "missing",
        )
    return _openrouter_client


def _get_bedrock():
    global _bedrock_client
    if _bedrock_client is None:
        import boto3
        _bedrock_client = boto3.client("bedrock-runtime", region_name=os.getenv("AWS_REGION", "us-east-1"))
    return _bedrock_client


def chat(system: str, messages: list[dict], max_tokens: int = 800, temperature: float = 0.6) -> str:
    """Returns assistant text. messages = [{role, content}, ...]"""
    if USE_BEDROCK:
        client = _get_bedrock()
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": max_tokens,
            "temperature": temperature,
            "system": system,
            "messages": messages,
        }
        resp = client.invoke_model(modelId=BEDROCK_MODEL, body=json.dumps(body))
        data = json.loads(resp["body"].read())
        return data["content"][0]["text"]

    client = _get_openrouter()
    full = [{"role": "system", "content": system}] + messages
    resp = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=full,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp.choices[0].message.content or ""
