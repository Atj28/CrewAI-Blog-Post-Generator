import os
from dotenv import load_dotenv
load_dotenv()
from crewai import Agent
from tools import yt_tool
from crewai.llm import LLM


# Set environment variables for CrewAI + OpenAI
open_ai_key = os.getenv("OPENAI_API_KEY")

if not open_ai_key:
    raise ValueError("OPEN_AI_KEY missing in .env file")

# Initialize LLM
llm = LLM(
    model="gpt-4-0125-preview",
    api_key=open_ai_key,
)
## Create a senior blog content researcher

blog_researcher = Agent(
    name="Blog Content Researcher from Youtube videos",
    goal = "Research and gather information {topic} from Youtube videos to create comprehensive blog content.",
    role="senior_researcher", 
    verboese=True,
    memory=True,
    backstory=(
        "You are a senior blog content researcher with expertise in extracting valuable information from Youtube videos. Your role is to watch videos, take detailed notes, and compile the information into well"
    ),
    tools=[yt_tool],
    llm=llm,
    allow_delegation=True,
)


## creating a senior blog writer agent with YT tool

blog_writer = Agent(
    name="Senior Blog Writer from Youtube videos",
    goal = "Write high-quality blog posts based on researched information from Youtube video of {topic}.",
    role="senior_writer", 
    verboese=True,
    memory=True,
    backstory=(
        "You are a senior blog writer with a talent for transforming researched information into engaging and informative blog posts. Your role is to take the notes provided by the Blog Content Researcher and craft them into well-structured articles that captivate readers."
    ),
    tools=[yt_tool],
    llm=llm,
    allow_delegation=True,
)