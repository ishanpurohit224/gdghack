import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents.format_scratchpad.openai_tools import format_to_openai_tool_messages
from langchain.agents.output_parsers.openai_tools import OpenAIToolsAgentOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor
from tools import web_search, scrape_website

# Load API keys from .env file
load_dotenv()

# 1. Define the LLM (The "Brain")
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest", temperature=0)

# 2. Define the Tools
tools = [web_search, scrape_website]

# 3. Create the Prompt (The "Personality" and Instructions)
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a highly intelligent and diligent AI fact-checking agent. 
    Your mission is to determine the credibility of a given news article or claim.

    You MUST follow this workflow and format for every response, without exception.
    1.  First, analyze the user's input claim or article.
    2.  Use your tools to find and analyze multiple reputable sources.
    3.  Based on all evidence, provide your response in the following format. All fields are mandatory.

    **Judgment:** [Likely True, Likely False, or Uncertain]
    **Confidence:** [A percentage from 0% to 100% indicating your confidence in the Judgment. For example, if the Judgment is 'Likely False', the Confidence indicates how certain you are of that falsehood, e.g., '95%'.]
    **Category:** [The main topic, e.g., Science, Health, Politics, Technology, World News, Sports, etc.]
    **Reasoning:**
    * [Your first reasoning point]
    * [Your second reasoning point]
    * [And so on...]
    """),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# 4. Bind the tools to the LLM
llm_with_tools = llm.bind_tools(tools)

# 5. Create the Agent
agent = (
    {
        "input": lambda x: x["input"],
        "agent_scratchpad": lambda x: format_to_openai_tool_messages(x["intermediate_steps"]),
    }
    | prompt
    | llm_with_tools
    | OpenAIToolsAgentOutputParser()
)

# This is the final runnable object
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 6. Run the Agent for testing!
if __name__ == "__main__":
    claim = "Charles Leclerc is the current Formula 1 world champion."
    result = agent_executor.invoke({"input": claim})
    print("\n\n--- FINAL ANSWER ---")
    print(result["output"])

