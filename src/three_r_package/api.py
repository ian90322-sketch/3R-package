"""FastAPI backend for semiconductor process analysis."""

from fastapi import FastAPI, File, HTTPException, UploadFile

from three_r_package.secom_analysis import analyze_secom

app = FastAPI(
    title="SECOM Analytics API",
    description="Semiconductor yield monitoring and process analysis.",
    version="0.2.0",
)


@app.get("/health")
def health():
    """Check whether the backend is running."""
    return {"status": "ok"}


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    """Upload a SECOM CSV file and return analysis results."""
    try:
        return analyze_secom(file.file)
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=f"{file.filename}: {error}",
        ) from error
