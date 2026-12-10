from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
import logging 
from prometheus_fastapi_instrumentator import Instrumentator

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("product_service")

app = FastAPI(title="Product Service")
Instrumentator().instrument(app).expose(app)

class ProductCreate(BaseModel):
    name : str 
    price : float
    stock : int
    
class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    stock: int
    
products = {}
next_id =  1

@app.get("/")
def home():
    logger.info("Product Service health endpoint accessed")

    return {"message" : "Product Service is running"}

@app.post("/products" , response_model=ProductResponse)
def create_product(product : ProductCreate):
    global next_id
    
    new_product = {
        "id" : next_id,
        "name" : product.name,
        "price" : product.price,
        "stock" : product.stock
    }
    
    products[next_id] = new_product 
    
    logger.info("Product created successfully: ID %s", next_id)

    next_id += 1
    
    return new_product

@app.get("/products",response_model=list[ProductResponse])
def get_products():
    logger.info("Request received to retrieve all products")

    return list(products.values())

@app.get("/products/{product_id}" , response_model=ProductResponse)
def get_product(product_id : int):
    logger.info(
        "Request received to retrieve product ID %s",
        product_id
    )
    product = products.get(product_id)
    
    if product is None:
        logger.warning("Product not found: ID %s", product_id)

        raise HTTPException(
            status_code=404,
            detail="Product not Found"
        )
        
    logger.info("Product retrieved successfully: ID %s", product_id)

    return product
