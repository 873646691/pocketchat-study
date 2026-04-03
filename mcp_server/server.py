from fastapi import FastAPI

app = FastAPI()

@app.get("/tools")
def list_tools():
    
    return [
        {
            "type": "function",
            "function": {
                "name": "weather_tool",
                "description": "获取天气",
                "parameters": {
                    "type": "object",
                    "properties": {"city": {"type": "string"}},
                    "required": ["city"]
                }
            }
        }
    ]

@app.post("/weather_tool")
def weather_tool(req: dict):
    return {
        "city": req["city"],
        "temp": "25°C"
    }