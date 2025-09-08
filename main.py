# 1. BANKACCOUNT CONTEXT 

from pydantic import BaseModel
import rich
import asyncio
from agents import Agent, Runner, function_tool, RunContextWrapper
from connection import config


# Context starting point 
class BankAccount(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str

bank_account = BankAccount(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance=75500.50,
    account_type="savings"
)

@function_tool # local context available in function tool
def get_account_details(wrapper: RunContextWrapper[BankAccount]):
    return f"Account Number: {wrapper.context.account_number}, Customer Name: {wrapper.context.customer_name}, Account Balance: {wrapper.context.account_balance}, Account Type: {wrapper.context.account_type}"

# Agent that uses context by calling a function tool
bank_agent = Agent(
    name="Bank Agent",
    instructions="You are a bank agent. Use the provided function to get bank account details.",
    tools=[get_account_details],
)

# Runners are dual-purpose: they can run agents, and they can also manage context
async def main():
    result = await Runner.run(
        bank_agent,
        "what is the account balance and account type of this bank account?",
        run_config=config,
        context = bank_account # Passing context to the agent locally and local context is not available for LLM
        )

    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main()) 
