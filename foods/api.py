from ninja import NinjaAPI, Schema 
from .models import Food 
from typing import List 


api = NinjaAPI(title="Smart Restaurant API")

class FoodOut(Schema):
    id: int
    name: str
    price: float
    is_available: bool 
    description: str 

@api.get("/menu",  response=List[FoodOut])
async def get_menu(request):
    foods = []
    async for item in Food.objects.all():
        foods.append(item)
    return foods 


@api.post("/add_food")
async def add_food(request,  name: str, price: float):
    food = await Food.objects.acreate(name=name, price=price)
    return {"id":  food.id,  "message":  f"{name} menyuya elave edildi!"}

@api.patch("/update_price/{food_id}")
async def update_price(request, food_id: int, new_price: float):
    food = await Food.objects.aget(id=food_id)
    food.price = new_price 
    await food.asave() 
    return {"status":  "Qiymet deyisdirildi"}


    