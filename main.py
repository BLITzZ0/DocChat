from fastapi import FastAPI

app = FastAPI()


# first test api

@app.get("/health")
def health():
    return {"status":" clearok"}