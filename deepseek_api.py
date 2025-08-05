import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv('API_KEY')
def check_grammar(text):
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",

        },
        data=json.dumps({
            "model": "deepseek/deepseek-r1:free",
            "messages": [
                {
                    "role": "user",
                    "content": f"исправь все орфографические и пунктуационные ошибки в этом тексте(недописывай ничего нового,исключительно исправь ошибки) и верни только результат исправления:{text} "
                }
            ],

        })
    )
    return response.json()['choices'][0]['message']['content']

