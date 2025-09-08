# 2. STUDENT PROFILE CONTEXT

from pydantic import BaseModel
import rich
import asyncio
from agents import Agent, Runner, function_tool, RunContextWrapper
from connection import config


# Context starting point 
class StudentProfile(BaseModel):
    student_id: str
    student_name: str
    current_semester: int
    total_courses: int

student = StudentProfile(
    student_id="STU-456",
    student_name="Hassan Ahmed",
    current_semester=4,
    total_courses=5
)

@function_tool # local context available in function tool
def get_student_info(wrapper: RunContextWrapper[StudentProfile]):
    return f"Student ID: {wrapper.context.student_id}, Student Name: {wrapper.context.student_name}, Current Semester: {wrapper.context.current_semester}, Total Courses: {wrapper.context.total_courses}"

# Agent that uses context by calling a function tool
student_agent = Agent(
    name="Student Agent",
    instructions="You are a student agent. Use the provided function to get student profile details.",
    tools=[get_student_info],
)

# Runners are dual-purpose: they can run agents, and they can also manage context
async def main():
    result = await Runner.run(
        student_agent,
        "show me the student profile?",
        run_config=config,
        context = student # Passing context to the agent locally and local context is not available for LLM
        )

    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())  