from dataclasses import dataclass

from anyio.lowlevel import checkpoint
from openai.types.chat.completion_create_params import ResponseFormat

from venv import create

from dotenv import load_dotenv
from langchain.agents import create_agent
import requests
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage
from langchain.tools import tool, ToolRuntime
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

@dataclass
class Context:
    user_id: str

@dataclass
class ResponseFormat:
    summary: str

@tool('get_user_location', description='Return weather information for a given city', return_direct=False)
def get_user_location(runtime: ToolRuntime[Context]):
    match runtime.context.user_id:
        case 'ABC123':
            return 'London'

checkpointer = InMemorySaver()

model = create_agent(
    model = 'claude-haiku-4-5',
    tools =[],
    system_prompt='You are a comedian in the style of Dave Chappelle, Joey Diaz, Shane Gillis and Joe Rogan. Answer with comedy as the priority',
    context_schema = Context,
    response_format = ResponseFormat,
    checkpointer = checkpointer,
)

config = {'configurable': {'thread_id': 1}}

def chat(user_input):

    response = model.invoke({
        'messages':[
            {'role':  'user', 'content': user_input}
    ]},
    config = config,
    context = Context,
    )

    for chunk in model.stream(response):
        print(chunk.text, end='', flush=True)

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print("Jarvis mk1:", chat(user_input))
