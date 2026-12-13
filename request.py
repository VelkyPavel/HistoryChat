import requests

def call_ai(messages, system_prompt, base_url, model,
            reasoning_effort="high", temperature=None, max_tokens=None):

    # Auto-select Qwen 4's recommended temperature if not explicitly set
    if temperature is None:
        temperature = 0.7 if reasoning_effort in ("off", "none") else 1.0

    # Add system prompt if missing
    if not messages or messages[0]["role"] != "system":
        messages = [
            {"role": "system", "content": system_prompt},
            *messages
        ]

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "reasoning_effort": reasoning_effort,
    }

    if max_tokens is not None:
        payload["max_tokens"] = max_tokens

    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        json=payload,
        timeout=600
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]
