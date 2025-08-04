from fastapi import FastAPI
import httpx

app = FastAPI()

# Your RapidAPI credentials
headers = {
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com",
    "x-rapidapi-key": "a5a4e3b146mshcbb26568c63bf35p12457fjsn19861754ed3b"
}

# Cricbuzz live matches endpoint
url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

@app.get("/live-matches")
async def get_live_matches():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            return response.json()
    except Exception as e:
        return {"error": str(e)}

# Run server when file is executed directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
