# Challenge-2: Setup and Testing Guide

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- FastAPI
- Google ADK (Google Agents Development Kit)
- SQLite3

### Installation

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the server:**
```bash
python main.py
```

The agent will be available at `http://localhost:8080`

---

## 🧪 Testing the Conversational Features

### Test 1: Add an Expense (Groceries)

**Conversation:**
```
You: "I need to add a grocery expense for $75.50"

Expected Agent Response:
"I can help you add a new expense! Let me verify the details:
 • Category: Groceries
 • Amount: $75.50
 
Would you like to add payer information or payment method? 
(These are optional)"
```

**Using curl:**
```bash
curl -X POST "http://localhost:8080/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Add a $75.50 grocery expense"}'
```

---

### Test 2: Add Expense with All Details

**Conversation:**
```
You: "Add an expense: Rent for $1500, paid by John with Bank Transfer on 2025-11-01"

Expected Agent Response:
"✅ Expense added successfully!
 • Category: Rent
 • Amount: $1,500.00
 • Date: 2025-11-01
 • Payer: John
 • Payment Method: Bank Transfer"
```

---

### Test 3: View All Expenses

**Conversation:**
```
You: "Show me all my expenses"

Expected Agent Response:
"✅ Retrieved X expense(s):

[Formatted list of all expenses with details]

Total Amount: $XXXX.XX"
```

---

### Test 4: Filter by Payment Method

**Conversation:**
```
You: "Show all Credit Card expenses"

Expected Agent Response:
"✅ Found X expense(s) paid with Credit Card

[Filtered list]

Total Credit Card Amount: $XXX.XX"
```

---

### Test 5: Update Expense Amount

**Conversation:**
```
You: "Update the groceries expense to $85"

Expected Agent Response:
"✅ Expense updated successfully!
 • Category: Groceries
 • Amount: $85.00 (updated from $75.50)
 • Other fields remain unchanged"
```

---

### Test 6: Delete an Expense

**Conversation:**
```
You: "Delete the entertainment expense"

Expected Agent Response:
"✅ Expense deleted successfully!
 The expense has been removed from your records."
```

---

### Test 7: Error Handling - Invalid Amount

**Conversation:**
```
You: "Add an expense for -$50"

Expected Agent Response:
"❌ Invalid Amount
The amount must be a positive number.
Please provide a valid positive amount."
```

---

### Test 8: Error Handling - Missing Category

**Conversation:**
```
You: "Add an expense for $100"

Expected Agent Response:
"I need more information:

❌ Missing Category
What type of expense is this? 
(Examples: Groceries, Rent, Utilities, Entertainment, Healthcare, etc.)"
```

---

## 📊 Test Scenarios Checklist

### Create Operations ✅
- [ ] Add single expense with required fields only
- [ ] Add expense with all optional fields
- [ ] Add multiple expenses in sequence
- [ ] Verify expense ID is generated
- [ ] Test with various categories
- [ ] Test with different payment methods
- [ ] Test date handling (with and without custom date)

### Read Operations ✅
- [ ] Retrieve all expenses
- [ ] Filter by Credit Card payment method
- [ ] Filter by Cash payment method
- [ ] Filter by Debit Card payment method
- [ ] Filter by Bank Transfer payment method
- [ ] Filter by non-existent payment method (should return empty)
- [ ] View expenses when database is empty

### Update Operations ✅
- [ ] Update amount only
- [ ] Update category only
- [ ] Update payer only
- [ ] Update payment method only
- [ ] Update description only
- [ ] Update multiple fields simultaneously
- [ ] Attempt to update non-existent expense
- [ ] Verify other fields remain unchanged

### Delete Operations ✅
- [ ] Delete existing expense
- [ ] Verify expense is removed
- [ ] Attempt to delete non-existent expense
- [ ] Confirm deletion message

### Validation ✅
- [ ] Test negative amounts (should fail)
- [ ] Test zero amount (should fail)
- [ ] Test empty category (should fail)
- [ ] Test invalid date format (should fail)
- [ ] Test valid date format (should succeed)
- [ ] Test missing expense ID for update (should fail)
- [ ] Test missing expense ID for delete (should fail)

### Error Handling ✅
- [ ] Invalid input displays helpful error message
- [ ] Agent suggests corrections
- [ ] Agent asks for re-entry
- [ ] No JSON output in responses
- [ ] All responses in natural language format

---

## 🔍 Debugging Tips

### Check if agent is running:
```bash
curl http://localhost:8080/health
```

### View database contents:
```bash
sqlite3 family_expenses.db "SELECT * FROM expenses;"
```

### Clear database for fresh testing:
```bash
rm family_expenses.db
```

---

## 📝 Sample Test Data

You can pre-populate the database with test data:

```python
# Add to a test script or run in Python REPL
from backend.models.data_models import Expense
from backend.repos.repo import Repo
from backend.services.service import Service
from datetime import datetime

repo = Repo("family_expenses.db")
service = Service(repo)

# Create test expenses
test_expenses = [
    Expense(
        category="Groceries",
        amount=75.50,
        date=datetime(2025, 11, 12),
        description="Weekly groceries",
        payer="Mark",
        payment_method="Credit Card"
    ),
    Expense(
        category="Rent",
        amount=1500.00,
        date=datetime(2025, 11, 1),
        description="Monthly rent",
        payer="John",
        payment_method="Bank Transfer"
    ),
    Expense(
        category="Utilities",
        amount=120.00,
        date=datetime(2025, 11, 10),
        description="Electric and water",
        payer="Sarah",
        payment_method="Credit Card"
    ),
]

# Add to database (run async if needed)
import asyncio
async def setup():
    for expense in test_expenses:
        await service.create_expense(expense)

asyncio.run(setup())
```

---

## 📱 Web Interface Testing

If `SERVE_WEB_INTERFACE = True` in `main.py`:

1. Open `http://localhost:8080/` in your browser
2. Look for the chat interface
3. Type conversational queries
4. Observe agent responses

---

## 🎯 Expected Success Criteria

✅ All CRUD operations work conversationally
✅ Agent understands natural language queries
✅ Error messages are helpful and non-technical
✅ No JSON output is shown to users
✅ Responses are formatted clearly
✅ Validation prevents invalid data
✅ Agent handles edge cases gracefully
✅ All operations are confirmed with plain language

---

## 🐛 Common Issues & Solutions

### Issue: Agent doesn't recognize commands
**Solution**: Ensure agent prompt is updated and all tools are registered in `agent.py`

### Issue: Expenses not saving to database
**Solution**: Check that `family_expenses.db` is writable and in the correct location

### Issue: Invalid date errors
**Solution**: Use YYYY-MM-DD format (e.g., 2025-11-12)

### Issue: Payment method filter returns no results
**Solution**: Check payment method spelling - ensure it matches exactly (case-insensitive)

### Issue: JSON output in responses
**Solution**: Agent prompt may not be applied - restart the server and check `prompt.py`

---

## 📚 Resources

- [Google ADK Documentation](https://ai.google.dev/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLite Python Documentation](https://docs.python.org/3/library/sqlite3.html)
- [Pydantic Documentation](https://docs.pydantic.dev/)

---

## ✨ Next Steps

After successful testing:

1. Deploy to Cloud Run or your preferred platform
2. Set up proper authentication
3. Add multi-user support with user IDs
4. Implement expense reports and analytics
5. Add family member roles (admin, viewer, etc.)
6. Enable data export (CSV, PDF)

---

**Happy Testing! 🎉**
