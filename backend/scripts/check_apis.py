"""Make one small request to each configured external API."""

import os
from pathlib import Path

import httpx
from dotenv import load_dotenv


def check(client, name, method, url, *, key=None, **kwargs):
    if key == "":
        print(f"{name}: SKIPPED (no key)")
        return True

    try:
        response = client.request(method, url, **kwargs)
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        print(f"{name}: FAIL (HTTP {error.response.status_code})")
        return False
    except (httpx.RequestError, ValueError) as error:
        # Report the error type without exposing request contents or credentials.
        print(f"{name}: FAIL ({type(error).__name__})")
        return False

    print(f"{name}: PASS")
    return True


def check_llm(client):
    provider = (os.getenv("LLM_PROVIDER") or "gemini").strip().lower()
    if provider == "gemini":
        key = os.getenv("GEMINI_API_KEY", "")
        return check(
            client,
            "Gemini",
            "POST",
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "gemini-3.5-flash-lite:generateContent",
            key=key,
            headers={"x-goog-api-key": key},
            json={"contents": [{"parts": [{"text": "Hello"}]}]},
        )
    if provider == "groq":
        key = os.getenv("GROQ_API_KEY", "")
        return check(
            client,
            "Groq",
            "POST",
            "https://api.groq.com/openai/v1/chat/completions",
            key=key,
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": "openai/gpt-oss-20b",
                "messages": [{"role": "user", "content": "Hello"}],
                "reasoning_effort": "low",
                "max_completion_tokens": 128,
            },
        )

    print("LLM: FAIL (LLM_PROVIDER must be gemini or groq)")
    return False


def main():
    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    sarvam_key = os.getenv("SARVAM_API_KEY", "")

    with httpx.Client(timeout=15) as client:
        weather_ok = check(
            client,
            "Open-Meteo",
            "GET",
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": 10.787,
                "longitude": 79.138,
                "current": "temperature_2m",
                "forecast_days": 1,
            },
        )
        llm_ok = check_llm(client)
        speech_ok = check(
            client,
            "Sarvam",
            "POST",
            "https://api.sarvam.ai/text-to-speech",
            key=sarvam_key,
            headers={"api-subscription-key": sarvam_key},
            json={
                "text": "இன்று நல்ல நாள்.",
                "language_code": "ta-IN",
                "model": "bulbul:v3",
                "speaker": "kavitha",
            },
        )

    return 0 if all((weather_ok, llm_ok, speech_ok)) else 1


if __name__ == "__main__":
    raise SystemExit(main())
