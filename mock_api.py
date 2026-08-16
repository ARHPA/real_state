from fastapi import FastAPI, Query
import pandas as pd
from typing import Optional, List

app = FastAPI(title="Real Estate Mock API")

# بارگذاری داده‌ها هنگام اجرای سرور در حافظه
df = pd.read_csv("properties.csv")

@app.get("/api/v1/search")
async def search_properties(
    neighborhood: Optional[str] = Query(None, description="نام محله"),
    min_price: Optional[int] = Query(None, description="حداقل قیمت"),
    max_price: Optional[int] = Query(None, description="حداکثر قیمت"),
    min_area: Optional[int] = Query(None, description="حداقل متراژ"),
    max_area: Optional[int] = Query(None, description="حداکثر متراژ"),
    rooms: Optional[int] = Query(None, description="تعداد اتاق")
):
    filtered_df = df.copy()

    # اعمال فیلترها بر اساس پارامترهای ورودی
    if neighborhood:
        filtered_df = filtered_df[filtered_df['neighborhood'].str.contains(neighborhood, na=False)]
    
    if min_price is not None:
        filtered_df = filtered_df[filtered_df['price'] >= min_price]
        
    if max_price is not None:
        filtered_df = filtered_df[filtered_df['price'] <= max_price]
        
    if min_area is not None:
        filtered_df = filtered_df[filtered_df['area'] >= min_area]
        
    if max_area is not None:
        filtered_df = filtered_df[filtered_df['area'] <= max_area]
        
    if rooms is not None:
        filtered_df = filtered_df[filtered_df['rooms'] == rooms]

    # بازگرداندن نتایج به صورت JSON
    return {
        "count": len(filtered_df),
        "results": filtered_df.to_dict(orient="records")
    }

@app.get("/health")
async def health_check():
    return {"status": "ok"}
