from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI(title="Weather Assistant (Manual + Gemini)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Extract the {weather_property} from the description."),
    ("user", "{weather_description}")
])

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", # Note: Recommended stable version
    temperature=0
)

parser = StrOutputParser()
chain = prompt | model | parser

class WeatherRequest(BaseModel):
    weather_property: str
    weather_description: str

@app.post("/weather")
def extract(payload: WeatherRequest):
    result = chain.invoke({
        "weather_property": payload.weather_property,
        "weather_description": payload.weather_description
    })
    return {"result": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=9000)