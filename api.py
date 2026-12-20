from fastapi import FastAPI

def create_app(state: dict) -> FastAPI:
    app = FastAPI(title="Edge AI Rescue Robot API", version="0.1.0")

    @app.get("/status")
    def status():
        return state

    @app.get("/health")
    def health():
        return {"ok": True}

    return app
