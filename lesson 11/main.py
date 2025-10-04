#from fastapi import FastAPI

# =====First Steps¶ =====


"""app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello pipiska"}"""

#uvicorn main:app  - запуск
#uvicorn main:app --reload  - ребут только для тестовых сред
#uvicorn main:app --reload  --port 8001  - сменить порт



# ===== Path Parameters =====

"""from fastapi import FastAPI

app = FastAPI()
@app.get("/items/{item_id}")
async def read_item(item_id):
    return {"item_id": item_id}"""

#Вы можете объявить тип параметра пути в функции, используя стандартные аннотации типов Python: item_id: int
#проверяет передано ли число в пути 0.1:8000/items/3  {"item_id":3}
"""from fastapi import FastAPI

app = FastAPI()
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id} #{"item_id":3}
"""


# ===== Declare a path parameter =====
#Объявите параметрa пути 0.1:8000/models/resnet   (alexnet/lenet)

"""from enum import Enum
from fastapi import FastAPI
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

app = FastAPI()

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}
"""

# ===== Query Parameters =====
#0.1:8000/items/?skip=0&limit=10
"""Запрос представляет собой набор пар «ключ-значение», которые следуют после символа «?» 
в URL-адресе и разделены символами «&».
"""

from fastapi import FastAPI
app = FastAPI()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}, {"item_name": "Bar2"}, {"item_name": "Bar3"}, {"item_name": "Bar4"}, {"item_name": "Bar5"}, {"item_name": "Bar6"}, {"item_name": "Bar7"}]
@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    return fake_items_db[skip : skip + limit]



# ===== Multiple path and query parameters =====
"""Вы можете объявить несколько параметров пути и параметров запроса одновременно, FastAPI знает, что есть что."""

"""from fastapi import FastAPI
app = FastAPI()
@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(
    user_id: int, item_id: str, q: str | None = None, short: bool = False
):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item
"""
#http://127.0.0.1:8000/users/22/items/cc  ===>
# ===> {"item_id":"cc","owner_id":22,"description":"This is an amazing item that has a long description"}