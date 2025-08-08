from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import contact

app = FastAPI(title="Contacto API")

# Permitir todo durante desarrollo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # Permitir todos los orígenes (temporalmente)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(contact.router)

@app.get("/")
def root():
    return {"message": "API funcionando"}
