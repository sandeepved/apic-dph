from fastapi import FastAPI, HTTPException, Request
import pandas as pd

app = FastAPI(title="CSV Data API")

# Load CSV once at startup
df = pd.read_csv("data.csv")

@app.get("/data")
def get_data(request: Request):
    # Start with the full dataset
    filtered_df = df.copy()
    
    # Filter dynamically based on URL query parameters (?col_name=value)
    for col, val in request.query_params.items():
        if col not in filtered_df.columns:
            raise HTTPException(
                status_code=400, 
                detail=f"Column '{col}' not found. Available columns: {list(df.columns)}"
            )
        # Convert column to string for flexible matching
        filtered_df = filtered_df[filtered_df[col].astype(str) == val]
        
    return filtered_df.to_dict(orient="records")

@app.get("/columns")
def get_columns():
    return {"columns": list(df.columns)}