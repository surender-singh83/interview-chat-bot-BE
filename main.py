from fastapi import FastAPI
from routes import upload, interview
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI interview Bot")

# ✅ Allow frontend origin
origins = [
    "http://localhost:5173",  # Vite React app
    "http://localhost:4173",  # Vite React app
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # allow all headers
)

app.include_router(upload.router, prefix="/api")
app.include_router(interview.router, prefix="/api")

@app.get("/")
def home():
    return {"message": "Interview Bot Running"}