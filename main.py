# Importing required classes and functions
from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio
import rich


# -------------------------
# Bank Account Model
# -------------------------
class BankAccount(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str

# Sample bank account data
bank_account = BankAccount(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance=75500.50,
    account_type="Savings"
)


# -------------------------
# Student Profile Model
# -------------------------
class StudentProfile(BaseModel):
    student_id: str
    student_name: str
    current_semester: int
    total_courses: int

# Sample student data
student = StudentProfile(
    student_id="STU-456",
    student_name="Hassan Ahmed",
    current_semester=4,
    total_courses=5
)


# -------------------------
# Library Book Model
# -------------------------
class LibraryBook(BaseModel):
    book_id: str
    book_title: str
    author_name: str
    is_available: bool

# Sample library book data
library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)


# -------------------------
# Function Tools
# -------------------------

# Tool: Fetch Bank Account Information
@function_tool
def get_bank_info(wrapper: RunContextWrapper[BankAccount]):
    return (
        f"Bank Account Information:\n"
        f"- Customer Name: {wrapper.context.customer_name}\n"
        f"- Account Number: {wrapper.context.account_number}\n"
        f"- Account Balance: {wrapper.context.account_balance}\n"
        f"- Account Type: {wrapper.context.account_type}"
    )


# Tool: Fetch Student Profile Information
@function_tool
def get_student_info(wrapper: RunContextWrapper[StudentProfile]):
    return (
        f"Student Profile:\n"
        f"- Name: {wrapper.context.student_name}\n"
        f"- Student ID: {wrapper.context.student_id}\n"
        f"- Current Semester: {wrapper.context.current_semester}\n"
        f"- Total Courses Enrolled: {wrapper.context.total_courses}"
    )


# Tool: Fetch Library Book Information
@function_tool
def get_book_info(wrapper: RunContextWrapper[LibraryBook]):
    status = "available" if wrapper.context.is_available else "not available"
    return (
        f"Library Book Information:\n"
        f"- Title: {wrapper.context.book_title}\n"
        f"- Book ID: {wrapper.context.book_id}\n"
        f"- Author: {wrapper.context.author_name}\n"
        f"- Status: {status}"
    )


# -------------------------
# Main Agent
# -------------------------
main_agent = Agent(
    name="Main Agent",
    instructions="You are a helpful assistant. Always use the tools provided to fetch user information.",
    tools=[get_bank_info, get_student_info, get_book_info]
)


# -------------------------
# Runner Function
# -------------------------
async def main():
    result = await Runner.run(
        main_agent,
        "Please provide the library book information.",
        run_config=config,
        context= library_book # context can be: student / bank_account / library_book
    )
    rich.print(result.final_output)


# -------------------------
# Script Execution
# -------------------------
if __name__ == "__main__":
    asyncio.run(main())
