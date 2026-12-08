from fastapi import FastAPI

app = FastAPI(
    title="Panhandle Plumbing Lead Engine"
)

@app.get("/")
def health():
    return {"status": "running"}

@app.get("/leads")
def get_leads():
    return [
        {
            "business_name": "Sample Plumbing",
            "city": "Navarre",
            "score": 95
        }
    ]