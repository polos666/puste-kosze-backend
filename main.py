from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Zezwól na połączenia z frontendem (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dla testów pozwalamy z każdego źródła, później możesz ograniczyć
    allow_methods=["*"],
    allow_headers=["*"],
)

# Przykładowe dane pustych koszy
kosze_puste = [
    {"kosz": "p1", "lokalizacja": "a8.2.4"},
    {"kosz": "p4", "lokalizacja": "b5.3.1"},
]

@app.get("/kosze/puste")
def get_puste_kosze():
    return kosze_puste
