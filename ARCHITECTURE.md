# Conversational Family Expense AgenticAI - Architecture & Design

## 🏗️ System Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface                           │
│  (Chat Interface / Web Frontend / API Client)               │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ User Query (Natural Language)
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              Google LLM Agent (Gemini 2.0-Flash)            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Agent Prompt (ROOT_AGENT_PROMPT)                    │   │
│  │ - Role & Capabilities Definition                    │   │
│  │ - Supported Operations & Categories                 │   │
│  │ - Response Format Guidelines                        │   │
│  │ - Input Validation Rules                            │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Tool Invocation Engine                              │   │
│  │ - Analyzes user intent                              │   │
│  │ - Selects appropriate tool                          │   │
│  │ - Extracts parameters from natural language         │   │
│  │ - Manages multi-step interactions                   │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Tool Calls with Parameters
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              Tool Layer (backend/agent/tools.py)            │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ RETRIEVAL TOOLS                                      │   │
│  │ ├─ get_expenses()                                   │   │
│  │ └─ get_expenses_by_payment_method(payment_method)  │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ CREATION TOOLS                                       │   │
│  │ └─ add_expense(category, amount, ...)               │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ UPDATE TOOLS                                         │   │
│  │ └─ update_expense(expense_id, fields...)            │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ DELETION TOOLS                                       │   │
│  │ └─ delete_expense(expense_id)                       │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Tool Responsibilities:                               │   │
│  │ - Input validation                                  │   │
│  │ - Error handling                                    │   │
│  │ - Response formatting                              │   │
│  │ - Database interaction delegation                  │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Tool Results
                     ▼
┌─────────────────────────────────────────────────────────────┐
│         Service Layer (backend/services/service.py)         │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Service Class Methods:                               │   │
│  │ - create_expense(expense)                           │   │
│  │ - get_expenses() -> List[Expense]                   │   │
│  │ - update_expense(id, expense)                       │   │
│  │ - delete_expense(id)                                │   │
│  │ - get_expenses_by_payment_method(method)            │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Responsibilities:                                           │
│  - Business logic orchestration                             │
│  - Service composition                                      │
│  - Data transformation                                      │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Repository Operations
                     ▼
┌─────────────────────────────────────────────────────────────┐
│          Repository Layer (backend/repos/repo.py)           │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Repository Methods:                                  │   │
│  │ - insert(expense) - Create                          │   │
│  │ - list() -> List[Expense] - Read                    │   │
│  │ - get(id) -> Expense - Read Single                  │   │
│  │ - update(expense) -> bool - Update                  │   │
│  │ - delete(id) -> int - Delete                        │   │
│  │ - init_db() - Database initialization               │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Responsibilities:                                           │
│  - SQLite database operations                              │
│  - SQL query execution                                      │
│  - Model serialization/deserialization                     │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ SQL Operations
                     ▼
┌─────────────────────────────────────────────────────────────┐
│         Database Layer (SQLite - family_expenses.db)        │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ expenses table:                                      │   │
│  │ ├─ id (TEXT, PRIMARY KEY) - UUID                    │   │
│  │ ├─ category (TEXT) - Expense category              │   │
│  │ ├─ amount (REAL) - Amount in dollars               │   │
│  │ ├─ date (TEXT) - ISO format date                   │   │
│  │ ├─ description (TEXT) - Expense description         │   │
│  │ ├─ payer (TEXT) - Person who paid                  │   │
│  │ └─ payment_method (TEXT) - Payment method          │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Persistence: Async SQLite with aiosqlite                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Data Flow Examples

### Example 1: Add Expense Flow

```
User Input (Natural Language)
"Add a $50 grocery expense paid by John with Credit Card"
            │
            ▼
LLM Agent Analysis
- Detects intent: CREATE
- Extracts parameters:
  * category: "Groceries"
  * amount: 50.0
  * payer: "John"
  * payment_method: "Credit Card"
            │
            ▼
Tool Invocation: add_expense()
- Validates inputs
- Formats date (defaults to today)
- Creates Expense object
- Calls service.create_expense()
            │
            ▼
Service Layer
- Passes to repository.insert()
            │
            ▼
Repository Layer
- Generates UUID for expense ID
- Converts Expense to database row
- Executes INSERT SQL
            │
            ▼
Database
- Stores expense in expenses table
- Returns to repository
            │
            ▼
Response Chain (Reverse)
Service → Tool → Formats response
            │
            ▼
Agent Formatting
- Adds success message
- Formats amount as "$50.00"
- Formats date as "YYYY-MM-DD"
            │
            ▼
User Receives
"✅ Expense added successfully!
 • Category: Groceries
 • Amount: $50.00
 • Payer: John
 • Payment Method: Credit Card"
```

---

### Example 2: Update Expense Flow

```
User Input (Natural Language)
"Update the groceries expense to $75"
            │
            ▼
LLM Agent Analysis
- Detects intent: UPDATE
- Extracts parameters:
  * amount: 75.0
  * Needs to identify which expense (groceries)
            │
            ▼
Tool Invocation: update_expense()
- Fetches all expenses via service.get_expenses()
- Searches for matching expense
- Validates new amount
- Updates only the amount field
- Calls service.update_expense()
            │
            ▼
Service Layer
- Passes updated expense to repository.update()
            │
            ▼
Repository Layer
- Executes UPDATE SQL
- Returns success/failure
            │
            ▼
Response Chain
Tool → Formats response with updated details
            │
            ▼
Agent Formatting
- Highlights changed field
- Shows new value
- Shows unchanged fields
            │
            ▼
User Receives
"✅ Expense updated successfully!
 • Amount: $75.00 (changed from $50.00)
 • Other fields unchanged"
```

### Example 3: Filter by Payment Method Flow

```
User Input (Natural Language)
"Show all Credit Card expenses"
            │
            ▼
LLM Agent Analysis
- Detects intent: FILTER/READ
- Extracts parameters:
  * payment_method: "Credit Card"
            │
            ▼
Tool Invocation: get_expenses_by_payment_method()
- Calls service.get_expenses()
- Filters for matching payment_method
- Calculates total amount
- Formats for display
            │
            ▼
Service Layer
- Calls repository.list() to get all expenses
            │
            ▼
Repository Layer
- Executes SELECT * SQL
- Converts database rows to Expense objects
- Returns List[Expense]
            │
            ▼
Tool Processing
- Filters results
- Formats amounts
- Sums totals
- Creates response structure
            │
            ▼
Agent Formatting
- Creates human-readable list
- Includes summary statistics
- Suggests next actions
            │
            ▼
User Receives
"✅ Found 3 expense(s) paid with Credit Card

[Formatted list with details]

Total: $XXX.XX"
```

---

## 🛡️ Validation & Error Handling

### Input Validation Layers

```
User Input
    │
    ▼
LLM Agent
├─ Natural language understanding
├─ Intent detection
└─ Parameter extraction
    │
    ▼
Tool Function
├─ Parameter type validation
├─ Range validation (amounts > 0)
├─ Format validation (dates)
├─ Required field validation
├─ Existence validation (for update/delete)
└─ Error response generation
    │
    ▼
Service Layer
├─ Business logic validation
├─ Data consistency checks
└─ Repository error handling
    │
    ▼
Repository Layer
├─ SQL constraint enforcement
└─ Database integrity checks
```

### Error Response Examples

```python
# Negative amount error
{
    "status": "error",
    "message": "Amount must be a positive number."
}

# Expense not found error
{
    "status": "error",
    "message": "Expense with ID 'xyz' not found."
}

# Invalid date format error
{
    "status": "error",
    "message": "Invalid date format. Please use YYYY-MM-DD format."
}

# Missing category error
{
    "status": "error",
    "message": "Category is required. Examples: Groceries, Rent, Utilities..."
}
```

---

## 🔄 Response Format Standardization

All tools return a consistent response structure:

```python
{
    # Always present
    "status": "success" | "error",
    "message": "Human-readable message",
    
    # Present for create operations
    "expense_id": "uuid-string",
    "details": { /* expense details */ },
    
    # Present for delete operations
    "deleted_id": "uuid-string",
    
    # Present for read/filter operations
    "count": integer,
    "expenses": [ /* array of expenses */ ],
    
    # Present for filter operations
    "total_amount": "$XXX.XX",
}
```

---

## 📊 Data Model

### Expense Model

```python
class Expense(BaseModel):
    id: Optional[str] = None  # Auto-generated UUID
    category: str             # Required
    amount: float             # Required, must be > 0
    date: datetime            # Required, defaults to now()
    description: Optional[str] = None
    payer: Optional[str] = None
    payment_method: Optional[str] = None
```

### Database Schema

```sql
CREATE TABLE expenses (
    id TEXT PRIMARY KEY,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    date TEXT NOT NULL,
    description TEXT,
    payer TEXT,
    payment_method TEXT
)
```

---

## 🚀 Asynchronous Operations

All database operations are **async** using `aiosqlite`:

```python
# Non-blocking database calls
async def insert(self, expense: Expense):
    async with aiosqlite.connect(self.db_path) as db:
        # Non-blocking INSERT
        await db.execute(...)
        await db.commit()

# Agent tool calls are awaitable
async def add_expense(...) -> dict:
    # Non-blocking service call
    created_expense = await service.create_expense(expense)
    return response
```

Benefits:
- High concurrency support
- Non-blocking I/O operations
- Better performance with multiple concurrent users
- Scalable to many simultaneous conversations

---

## 🔐 Security Considerations

1. **Input Validation**: All user inputs are validated before processing
2. **SQL Injection Prevention**: Using parameterized queries with `?` placeholders
3. **Type Safety**: Pydantic models enforce data types
4. **Error Information**: Generic error messages to prevent information leakage
5. **UUID IDs**: Non-sequential IDs prevent enumeration attacks

Example of safe SQL:
```python
# ✅ Safe - parameterized query
await db.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))

# ❌ Unsafe - string interpolation (DON'T DO THIS)
await db.execute(f"DELETE FROM expenses WHERE id = '{expense_id}'")
```

---

## 📈 Scalability Considerations

### Current Implementation (Single User)
- SQLite database suitable for single user/family
- Async operations support multiple concurrent requests
- Works well for < 1000 expenses

### Future Enhancements for Multi-User
1. **Multi-tenant Support**: Add user_id to expenses table
2. **PostgreSQL Migration**: For multi-user production systems
3. **Caching**: Redis for frequently accessed data
4. **Rate Limiting**: Prevent abuse
5. **Authentication**: User verification
6. **Audit Logging**: Track all changes

---

## 🧪 Testing Strategy

### Unit Tests
- Test individual tool functions in isolation
- Test validation logic
- Test error handling

### Integration Tests
- Test tool → service → repository flow
- Test database operations
- Test data persistence

### Conversation Tests
- Test multi-step conversations
- Test error recovery
- Test natural language understanding

### E2E Tests
- Complete user workflows
- Multi-operation sequences
- Error scenarios

---

## 📚 Code Organization

```
backend/
├── agent/
│   ├── agent.py          # LLM agent configuration
│   ├── prompt.py         # Agent system prompt
│   └── tools.py          # Tool implementations (CRUD operations)
├── models/
│   └── data_models.py    # Pydantic data models
├── services/
│   └── service.py        # Business logic layer
├── repos/
│   └── repo.py           # Database access layer
├── routers/
│   └── expenses.py       # FastAPI REST endpoints
├── main.py               # FastAPI app setup
├── constants.py          # Configuration
└── requirements.txt      # Dependencies
```

---

## 🔗 Key Design Principles Applied

1. **Separation of Concerns**: Each layer has specific responsibilities
2. **DRY (Don't Repeat Yourself)**: Shared validation and formatting logic
3. **SOLID Principles**: 
   - Single Responsibility: Each class/function does one thing
   - Open/Closed: Easy to extend with new operations
   - Dependency Injection: Service receives repo as dependency
4. **Async/Await**: Non-blocking I/O throughout
5. **Error Propagation**: Errors bubble up with context
6. **User-Centric Design**: Responses in natural language

---

## 🎓 Learning Outcomes

This architecture demonstrates:
- ✅ Conversational AI integration with LLMs
- ✅ Layered application architecture
- ✅ Asynchronous Python programming
- ✅ Tool-augmented language models
- ✅ Input validation and error handling
- ✅ Database design and SQL
- ✅ RESTful API design
- ✅ Pydantic data modeling

---

This redesigned architecture enables a fully conversational experience while maintaining clean, scalable code.
