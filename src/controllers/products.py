from fastapi import APIRouter
import json
from typing import Optional

router = APIRouter(prefix="/products", tags=["products"])

FILE_NAME = "data.json"


# ---------- Работа с JSON ----------

def read_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def write_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


# ---------- GET (с сортировкой) ----------

@router.get("/")
async def get_products(sorting: Optional[str] = None):
    data = read_data()

    if sorting == "asc":
        data = sorted(data, key=lambda x: x["name"])
    elif sorting == "desc":
        data = sorted(data, key=lambda x: x["name"], reverse=True)

    return {
        "products": data,
        "total": len(data)
    }


# ---------- POST ----------

@router.post("/")
async def create_product(product: dict):
    data = read_data()

    product["id"] = len(data) + 1
    data.append(product)

    write_data(data)

    return {"message": "Создано", "product": product}


# ---------- PUT ----------

@router.put("/{product_id}")
async def update_product(product_id: int, updated_product: dict):
    data = read_data()

    for item in data:
        if item["id"] == product_id:
            item.update(updated_product)
            write_data(data)
            return {"message": "Обновлено", "product": item}

    return {"error": "Не найдено"}


# ---------- DELETE ----------

@router.delete("/{product_id}")
async def delete_product(product_id: int):
    data = read_data()

    new_data = [item for item in data if item["id"] != product_id]

    write_data(new_data)

    return {"message": "Удалено"}