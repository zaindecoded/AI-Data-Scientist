from fastapi import APIRouter, UploadFile, File

router = APIRouter(tags=["datasets"])


@router.get("/")
def list_datasets():
    return {"datasets": []}


@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    return {"filename": file.filename, "status": "uploaded"}
