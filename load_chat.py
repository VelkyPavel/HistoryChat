import json

def load_chat_messages(file_path="test.json"):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    messages = [
        {"role": "system", "content": "You are a helpful AI assistant."}
    ]

    for item in data:
        if item.get("role") in ("user", "assistant"):
            content = item.get("content")
            if isinstance(content, str):
                messages.append({
                    "role": item["role"],
                    "content": content
                })

    return messages

def save_chat_messages(messages, file_path):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)