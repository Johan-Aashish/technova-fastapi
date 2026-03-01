from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import re
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/execute")
def execute(q: str):
    if not q:
        raise HTTPException(status_code=400, detail="Query parameter 'q' required")

    q_lower = q.lower()

    # 1. Ticket Status
    if "ticket" in q_lower:
        match = re.search(r'\d+', q)
        if match:
            return {
                "name": "get_ticket_status",
                "arguments": json.dumps({
                    "ticket_id": int(match.group())
                })
            }

    # 2. Schedule Meeting
    if "schedule" in q_lower and "meeting" in q_lower:
        date = re.search(r'\d{4}-\d{2}-\d{2}', q)
        time = re.search(r'\d{2}:\d{2}', q)
        room = re.search(r'Room\s+\w+', q)

        if date and time and room:
            return {
                "name": "schedule_meeting",
                "arguments": json.dumps({
                    "date": date.group(),
                    "time": time.group(),
                    "meeting_room": room.group()
                })
            }

    # 3. Expense Balance
    if "expense" in q_lower:
        match = re.search(r'\d+', q)
        if match:
            return {
                "name": "get_expense_balance",
                "arguments": json.dumps({
                    "employee_id": int(match.group())
                })
            }

    # 4. Performance Bonus
    if "bonus" in q_lower:
        numbers = re.findall(r'\d+', q)
        if len(numbers) >= 2:
            return {
                "name": "calculate_performance_bonus",
                "arguments": json.dumps({
                    "employee_id": int(numbers[0]),
                    "current_year": int(numbers[1])
                })
            }

    # 5. Office Issue
    if "issue" in q_lower:
        numbers = re.findall(r'\d+', q)
        dept = re.search(r'Facilities|HR|IT', q, re.IGNORECASE)

        if numbers and dept:
            return {
                "name": "report_office_issue",
                "arguments": json.dumps({
                    "issue_code": int(numbers[0]),
                    "department": dept.group()
                })
            }

    raise HTTPException(status_code=400, detail="Could not understand query")
