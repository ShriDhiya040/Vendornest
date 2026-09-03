from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.vendor_router import router as vendor_router
from app.api.contract_router import router as contract_router
from app.api.gemini_router import router as gemini_router
from app.api.search_router import router as search_router
from app.api.rag_router import router as rag_router
from app.api.groq_router import router as groq_router
from app.api.kpi_router import router as kpi_router 

app = FastAPI(
    title="VendorNest API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Existing Routers
app.include_router(vendor_router)
app.include_router(contract_router)
app.include_router(gemini_router)

# Semantic Search Router
app.include_router(search_router)
app.include_router(rag_router)
app.include_router(groq_router)
app.include_router(kpi_router)


@app.get("/")
def home():
    return {
        "message": "VendorNest API Running"
    }