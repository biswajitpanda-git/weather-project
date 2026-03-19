from fastapi import FastAPI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langserve import add_routes
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI(
    title="Weather Assistant (LangServe + Gemini)",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Extract the {weather_property} from the weather description."),
    ("user", "{weather_description}")
])

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

parser = StrOutputParser()

chain = prompt | model | parser

add_routes(app, chain, path="/weather")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)