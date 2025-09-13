from fastapi import FastAPI
from app.db.session import engine, Base

# Import routers (must exactly match file names under app/api/routes)
from app.api.routes.auth import router as auth_router
from app.api.routes.land import router as land_router
from app.api.routes.transfer import router as transfer_router
from app.api.routes.users import router as users_router   # 👈 add this

app = FastAPI(title="LandChain API")

# Register routers
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])  # 👈 add this
app.include_router(land_router, prefix="/lands", tags=["lands"])
app.include_router(transfer_router, prefix="/transfer", tags=["transfer"])

@app.get("/")
async def root():
    return {"message": "Hello from LandChain API"}
