from fastapi import FastAPI

app = FastAPI(
    title="AutoApply AI",
    description="AI-Powered Job Application Assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "AutoApply AI Backend Running 🚀"
    }