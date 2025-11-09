import pandas as pd
import io
from fastapi import FastAPI, UploadFile, File
from functions import run_cleaning_pipeline

app = FastAPI(title="API Otomasi SHSD")

@app.post("/clean-data/")
async def clean_data(file: UploadFile = File(...)):
    """
    Endpoint API untuk menjalankan Otomasi No. 1 (Standarisasi).
    """
    try:
        contents = await file.read()
        
        try:
            df = pd.read_csv(io.BytesIO(contents), encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(io.BytesIO(contents), encoding='latin1')

        df_cleaned = run_cleaning_pipeline(df)
        
        return df_cleaned.to_dict(orient='records')

    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def root():
    return {"status": "API Otomasi SHSD berjalan."}