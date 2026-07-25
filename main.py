from fastapi import FastAPI
from routes import auth, user, transaction, category, saving_goal, report
from database import Base, engine

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return "Hello World"


@app.get("/healthcheck")
def healthcheck():
    return {"status": "ok"}



# Include routers
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(transaction.router)
app.include_router(category.router)
app.include_router(saving_goal.router)
app.include_router(report.router)