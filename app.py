from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, ValidationError
from typing import Any, Dict
import json

app = FastAPI(title="API Guard Demo", version="0.1.0")


@app.get("/health")
async def health() -> Dict[str, str]:
    """Simple health check."""
    return {"status": "ok"}


class SampleRequest(BaseModel):
    """Example payload that the guard would validate."""
    user_id: int = Field(..., gt=0, description="Positive integer identifier of the user")
    action: str = Field(..., min_length=1, max_length=50, description="Action name")
    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Optional free‑form metadata attached to the request",
    )


class ValidationResult(BaseModel):
    """Result returned by the demo endpoint."""
    valid: bool
    errors: Dict[str, str] | None = None
    documentation: Dict[str, Any] | None = None


def generate_documentation(model: BaseModel) -> Dict[str, Any]:
    """Create a minimal OpenAPI‑like description for the given model."""
    schema = model.schema()
    return {
        "title": schema.get("title", "Model"),
        "type": "object",
        "properties": schema.get("properties", {}),
        "required": schema.get("required", []),
        "description": schema.get("description", ""),
    }


@app.post("/validate", response_model=ValidationResult)
async def validate(request: Request):
    """
    Demo endpoint that validates incoming JSON against SampleRequest,
    returns validation status and generated documentation.
    """
    try:
        payload = await request.json()
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    try:
        validated = SampleRequest(**payload)
        return ValidationResult(
            valid=True,
            errors=None,
            documentation=generate_documentation(SampleRequest),
        )
    except ValidationError as exc:
        # Convert pydantic errors to a simple dict
        error_dict = {e["loc"][0]: e["msg"] for e in exc.errors()}
        return ValidationResult(
            valid=False,
            errors=error_dict,
            documentation=generate_documentation(SampleRequest),
        )
