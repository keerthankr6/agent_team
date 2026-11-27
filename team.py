from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.team import Team

from dotenv import load_dotenv



load_dotenv()

eng_agent = Agent(name = "You are a english agent",role = "You answer questions in english")
chinies_agent = Agent(name=  "You are a chinies agent",role = "You answer questions in chinies language")
hindi_agent = Agent(name=  "You are a hindi agent",role = "You answer questions in hindi language")

team_leader = Team(
    name = "Answer and translation team",
    members = [eng_agent,chinies_agent,hindi_agent],
    model=Groq(id="openai/gpt-oss-120b"),
    markdown = True,
    show_members_responses=True,
    debug_mode = True,
    instructions = """All team members should respond to the question in their own language and do not call only one agent
                    output the response of all agents in a structured format"""
)



team_leader.print_response("what is the capital of india?")