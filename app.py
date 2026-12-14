from fastapi import FastAPI, HTTPException, Request
import pandas as pd
import uvicorn

app = FastAPI(title="CSV Data API")

# Load CSV once at startup
df = pd.read_csv("data.csv")

@app.get("/data")
def get_data(request: Request):
    filtered_df = df.copy()
    
    for col, val in request.query_params.items():
        if col not in filtered_df.columns:
            raise HTTPException(
                status_code=400, 
                detail=f"Column '{col}' not found. Available columns: {list(df.columns)}"
            )
        filtered_df = filtered_df[filtered_df[col].astype(str) == val]
    
    # Replace Pandas NaN with None so it serializes cleanly to JSON null
    clean_df = filtered_df.astype(object).where(pd.notnull(filtered_df), None)
    return clean_df.to_dict(orient="records")

@app.get("/columns")
def get_columns():
    return {"columns": list(df.columns)}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8080)