# What is FastAPI?

**FastAPI** is a modern, fast (high-performance) web framework for building APIs with Python 3.7+ based on standard Python type hints.

## Key Features:

1. **Fast**: Very high performance, comparable to NodeJS and Go (thanks to Starlette and Pydantic)
2. **Easy to Use**: Simple and intuitive API design
3. **Automatic Documentation**: Automatically generates interactive API documentation (Swagger UI)
4. **Type Safety**: Based on Python type hints, catches errors early
5. **Modern Python**: Uses Python 3.7+ features like async/await
6. **Standards-Based**: Based on (and fully compatible with) the open standards for APIs: OpenAPI and JSON Schema

## Why We're Using It:

- **Replaces ASP.NET Core**: Similar to your C# backend, but in Python
- **Automatic API Docs**: Visit `http://localhost:5000/docs` to see interactive API documentation
- **Type Validation**: Automatically validates request/response data
- **Async Support**: Handles concurrent requests efficiently
- **CORS Built-in**: Easy to configure for your React frontend

## Example:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

@app.post("/items/")
async def create_item(item: Item):
    return {"message": f"Created {item.name}"}
```

This automatically:
- Validates the request body matches the `Item` model
- Generates API documentation
- Provides type hints for your IDE

## Alternative Frameworks:

If you prefer, we could use:
- **Flask**: More traditional, simpler but less features
- **Django**: Full-featured but heavier
- **FastAPI**: Best balance of features and performance (recommended)

FastAPI is the best choice for modern Python APIs!


