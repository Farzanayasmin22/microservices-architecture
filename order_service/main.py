from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
import httpx 
import logging 
from prometheus_fastapi_instrumentator import Instrumentator

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("order_service")

app = FastAPI(title="Order Service")
Instrumentator().instrument(app).expose(app)

user_url = "http://127.0.0.1:8003"
product_url = "http://127.0.0.1:8001"

class Order(BaseModel):
    user_id : int
    product_id : int
    quantity : int
    
orders = {}
next_order_id =1

@app.get("/")
def home():
    return {"message" : "Order Service is Running"}

@app.post("/orders")
async def create_order(order : Order):
    global next_order_id
    
    if order.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be above zero"
        )
        
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            
            product_response = await client.get(
            f"{product_url}/products/{order.product_id}"      
            )
            
            user_response = await client.get(
                f"{user_url}/users/{order.user_id}"
            )
    
    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="User and Product Service is unavailable"
        )
        
    if user_response.status_code == 404:
        raise HTTPException(status_code=404, detail="User not found")

    if user_response.is_error:
        raise HTTPException(
            status_code=502,
            detail="Failed to verify user"
        )

    if product_response.status_code == 404:
        raise HTTPException(status_code=404, detail="Product not found")

    if product_response.is_error:
        raise HTTPException(
            status_code=502,
            detail="Failed to retrieve product"
        )
        
    product = product_response.json()
    user = user_response.json()
    
    if product["stock"] < order.quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )
        
    order_data = {
        "id": next_order_id,
        "user_id": user["id"],
        "user_name": user["name"],
        "product_id": product["id"],
        "product_name": product["name"],
        "quantity": order.quantity,
        "total_price": round(product["price"] * order.quantity, 2),
        "status": "created"
    }
    
    orders[next_order_id] = order_data
    next_order_id += 1

    return order_data


@app.get("/orders")
def get_orders():
    return list(orders.values())


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = orders.get(order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return order
        
    