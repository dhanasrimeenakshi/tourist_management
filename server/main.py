# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# from server.routers.users import router as users_router
# from server.routers.reviews import router as reviews_router
# from server.routers.bookings import router as bookings_router

# from server.database import Base,engine
# from server.models import users, review, booking 

# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.include_router(users_router)
# app.include_router(reviews_router)
# app.include_router(bookings_router)

# @app.get("/")
# def root():
#     return {"message": "Tourist Management API is running"}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from server.routers.users import router as users_router
from server.routers.reviews import router as reviews_router
from server.routers.bookings import router as bookings_router
from server.routers.payment import router as payment_router  

# Import DB and models
from server.database import Base, engine
from server.models import users, review, booking, payment  

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS config to allow frontend (React) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(users_router)
app.include_router(reviews_router)
app.include_router(bookings_router)
app.include_router(payment_router)  

@app.get("/")
def root():
    return {"message": "Tourist Management API is running"}

