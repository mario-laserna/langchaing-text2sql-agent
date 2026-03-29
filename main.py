import os
from dotenv import load_dotenv
from fastmcp import FastMCP
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent, SQLDatabaseToolkit
from langchain.memory import ConversationBufferMemory
from langchain_core.messages import SystemMessage
from langchain_core.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
)

# Load environment variables
load_dotenv()

# Initialize FastMCP
mcp = FastMCP("ClientesAgent")

# Database setup
db_path = "clientes.db"
db = SQLDatabase.from_uri(f"sqlite:///{db_path}")

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Setup SQL Toolkit
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

# Setup Memory
# We use a standard ConversationBufferMemory
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# Custom Prompt to explicitly include chat_history
# This ensures the agent can use previous context
SQL_PREFIX = """You are an agent designed to interact with a SQL database.
Given an input question, create a syntactically correct sqlite query to run, then look at the results of the query and return the answer.
Unless the user specifies a specific number of examples they wish to obtain, always limit your query to at most 10 results.
You can order the results by a relevant column to return the most interesting examples in the database.
Never query for all the columns from a specific table, only ask for the relevant columns given the question.
You have access to tools for interacting with the database.
Only use the below tools. Only use the information returned by the below tools to construct your final answer.
You MUST double check your query before executing it. If you get an error while executing a query, rewrite the query and try again.

DO NOT make any DML statements (INSERT, UPDATE, DELETE, DROP etc.) to the database.

If the question does not seem related to the database, just return "I don't know" as the answer.
"""

full_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SQL_PREFIX),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ]
)

# Create SQL Agent
agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True,
    agent_type="openai-functions",
    # Pass the prompt and memory in agent_executor_kwargs
    agent_executor_kwargs={"memory": memory, "prompt": full_prompt}
)

@mcp.tool()
def ask_agent(question: str) -> str:
    """Answers questions about the database using a SQL agent with memory."""
    response = agent_executor.invoke({"input": question})
    return response["output"]

if __name__ == "__main__":
    # Keep the MCP server line as requested
    print("\n--- Starting MCP Server ---")
    mcp.run(transport="http", port=8090)
