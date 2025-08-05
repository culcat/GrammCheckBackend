from fastapi import FastAPI
from deepseek_api import check_grammar
app = FastAPI()


@app.get("/check/{text}")
async def check(text: str):
    return {"result": check_grammar(text)}