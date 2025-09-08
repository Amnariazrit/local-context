# 3. LIBRARY BOOK CONTEXT

import asyncio
import rich
from agents import Agent, Runner, function_tool, RunContextWrapper
from connection import config
from pydantic import BaseModel

# Context starting point
class LibraryBook(BaseModel):
    book_id: str
    book_title: str
    author_name: str
    is_available: bool

library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)

@function_tool  # local context available in function tool
def get_book_info(wrapper:RunContextWrapper[LibraryBook]):
    return wrapper.context

# Agent that uses context by calling a function tool
library_agent = Agent(
    name="Library Agent",
    instructions="You are a library agent. Use the provided function to get libraray book details. When asked about book availability, respond with 'Yes' or 'No'. The title and author name is important.",
    tools=[get_book_info],
)

# Runners are dual-purpose: they can run agents, and they can also manage context
async def main():
    result = await Runner.run(
        library_agent,
        "what is the book title and author name of this library book? Is it available?",
        run_config=config,
        context = library_book  # Passing context to the agent locally and local context is not available for LLM
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())