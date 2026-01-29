import requests, os, random, json
from typing import Dict, Optional, List
from datetime import datetime
from models.data_models import Expense
from services.service import Service
from repos.repo import Repo
from constants import DB_NAME

repo = Repo(DB_NAME)
service = Service(repo)

# ==================== RETRIEVAL TOOLS ====================

async def get_expenses() -> dict:
    """
    Retrieves all expense records from the database.
    Use this to show users all their expenses.
    Returns a list of all expenses with details like category, amount, date, payer, and payment method.
    """
    try:
        expenses = await service.get_expenses()
        if not expenses:
            return {
                "status": "success",
                "message": "No expenses found in the database.",
                "expenses": []
            }
        
        # Format expenses for display
        formatted_expenses = []
        for expense in expenses:
            formatted_expenses.append({
                "id": expense.id,
                "category": expense.category,
                "amount": f"${expense.amount:.2f}",
                "date": expense.date.strftime("%Y-%m-%d") if hasattr(expense.date, 'strftime') else str(expense.date),
                "description": expense.description or "N/A",
                "payer": expense.payer or "N/A",
                "payment_method": expense.payment_method or "N/A"
            })
        
        return {
            "status": "success",
            "message": f"Retrieved {len(formatted_expenses)} expense(s).",
            "count": len(formatted_expenses),
            "expenses": formatted_expenses
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to retrieve expenses: {str(e)}"
        }


async def get_expenses_by_payment_method(payment_method: str) -> dict:
    """
    Retrieves all expenses paid using a specific payment method.
    Parameters:
    - payment_method: The payment method to filter by (e.g., 'Credit Card', 'Cash', 'Debit Card', 'Bank Transfer')
    
    Returns expenses matching the specified payment method.
    """
    try:
        expenses = await service.get_expenses()
        
        if not expenses:
            return {
                "status": "success",
                "message": f"No expenses found for payment method: {payment_method}",
                "expenses": []
            }
        
        # Filter expenses by payment method
        filtered_expenses = [
            e for e in expenses 
            if e.payment_method and e.payment_method.lower() == payment_method.lower()
        ]
        
        if not filtered_expenses:
            return {
                "status": "success",
                "message": f"No expenses found for payment method: {payment_method}",
                "expenses": []
            }
        
        # Format expenses for display
        formatted_expenses = []
        total_amount = 0
        for expense in filtered_expenses:
            amount = float(expense.amount)
            total_amount += amount
            formatted_expenses.append({
                "id": expense.id,
                "category": expense.category,
                "amount": f"${amount:.2f}",
                "date": expense.date.strftime("%Y-%m-%d") if hasattr(expense.date, 'strftime') else str(expense.date),
                "description": expense.description or "N/A",
                "payer": expense.payer or "N/A",
                "payment_method": expense.payment_method
            })
        
        return {
            "status": "success",
            "message": f"Found {len(formatted_expenses)} expense(s) paid with {payment_method}",
            "count": len(formatted_expenses),
            "total_amount": f"${total_amount:.2f}",
            "expenses": formatted_expenses
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to retrieve expenses by payment method: {str(e)}"
        }

# ==================== CREATION TOOLS ====================

async def add_expense(category: str, amount: float, description: Optional[str] = None, 
                      payer: Optional[str] = None, payment_method: Optional[str] = None,
                      date: Optional[str] = None) -> dict:
    """
    Adds a new expense to the database.
    
    Parameters:
    - category: The expense category (e.g., 'Groceries', 'Rent', 'Utilities', 'Entertainment')
    - amount: The expense amount (numeric value)
    - description: Optional description of the expense
    - payer: Optional name of the person who paid
    - payment_method: Optional payment method (e.g., 'Credit Card', 'Cash', 'Debit Card')
    - date: Optional date in YYYY-MM-DD format (defaults to today)
    
    Returns confirmation with the newly created expense ID.
    """
    try:
        # Parse date if provided, otherwise use today
        if date:
            try:
                expense_date = datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                return {
                    "status": "error",
                    "message": f"Invalid date format. Please use YYYY-MM-DD format. Received: {date}"
                }
        else:
            expense_date = datetime.now()
        
        # Validate amount
        try:
            amount = float(amount)
            if amount <= 0:
                return {
                    "status": "error",
                    "message": "Amount must be a positive number."
                }
        except (ValueError, TypeError):
            return {
                "status": "error",
                "message": f"Invalid amount. Please provide a valid number. Received: {amount}"
            }
        
        # Validate category
        if not category or category.strip() == "":
            return {
                "status": "error",
                "message": "Category is required. Examples: Groceries, Rent, Utilities, Entertainment, Healthcare"
            }
        
        # Create expense object
        expense_data = {
            "category": category.strip(),
            "amount": amount,
            "date": expense_date,
            "description": description.strip() if description else None,
            "payer": payer.strip() if payer else None,
            "payment_method": payment_method.strip() if payment_method else None
        }
        
        expense = Expense(**expense_data)
        created_expense = await service.create_expense(expense)
        
        return {
            "status": "success",
            "message": f"Expense added successfully!",
            "expense_id": created_expense.id,
            "details": {
                "category": created_expense.category,
                "amount": f"${created_expense.amount:.2f}",
                "date": created_expense.date.strftime("%Y-%m-%d") if hasattr(created_expense.date, 'strftime') else str(created_expense.date),
                "description": created_expense.description or "N/A",
                "payer": created_expense.payer or "N/A",
                "payment_method": created_expense.payment_method or "N/A"
            }
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to add expense: {str(e)}"
        }

# ==================== UPDATE TOOLS ====================

async def update_expense(expense_id: str, amount: Optional[float] = None, 
                        category: Optional[str] = None, description: Optional[str] = None,
                        payer: Optional[str] = None, payment_method: Optional[str] = None) -> dict:
    """
    Updates an existing expense record.
    
    Parameters:
    - expense_id: The ID of the expense to update (required)
    - amount: New amount (optional)
    - category: New category (optional)
    - description: New description (optional)
    - payer: New payer name (optional)
    - payment_method: New payment method (optional)
    
    Only the fields you want to change need to be provided.
    Returns confirmation of the update.
    """
    try:
        # First, fetch the existing expense
        existing_expense = await service.get_expenses()
        expense_to_update = None
        
        for exp in existing_expense:
            if exp.id == expense_id:
                expense_to_update = exp
                break
        
        if not expense_to_update:
            return {
                "status": "error",
                "message": f"Expense with ID '{expense_id}' not found."
            }
        
        # Update only the provided fields
        if category:
            expense_to_update.category = category.strip()
        
        if amount is not None:
            try:
                amount = float(amount)
                if amount <= 0:
                    return {
                        "status": "error",
                        "message": "Amount must be a positive number."
                    }
                expense_to_update.amount = amount
            except (ValueError, TypeError):
                return {
                    "status": "error",
                    "message": f"Invalid amount. Please provide a valid number."
                }
        
        if description is not None:
            expense_to_update.description = description.strip() if description else None
        
        if payer is not None:
            expense_to_update.payer = payer.strip() if payer else None
        
        if payment_method is not None:
            expense_to_update.payment_method = payment_method.strip() if payment_method else None
        
        # Update in service
        updated = await service.update_expense(expense_id, expense_to_update)
        
        return {
            "status": "success",
            "message": f"Expense '{expense_id}' updated successfully!",
            "expense_id": updated.id,
            "details": {
                "category": updated.category,
                "amount": f"${updated.amount:.2f}",
                "date": updated.date.strftime("%Y-%m-%d") if hasattr(updated.date, 'strftime') else str(updated.date),
                "description": updated.description or "N/A",
                "payer": updated.payer or "N/A",
                "payment_method": updated.payment_method or "N/A"
            }
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to update expense: {str(e)}"
        }

# ==================== DELETION TOOLS ====================

async def delete_expense(expense_id: str) -> dict:
    """
    Deletes an expense record by ID.
    
    Parameters:
    - expense_id: The ID of the expense to delete (required)
    
    Returns confirmation of the deletion.
    """
    try:
        result = await service.delete_expense(expense_id)
        
        return {
            "status": "success",
            "message": f"Expense '{expense_id}' deleted successfully!",
            "deleted_id": expense_id
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to delete expense: {str(e)}"
        }

# ==================== ANALYSIS TOOLS ====================

async def total_monthly_expense_tool(month: int, year: Optional[int] = None) -> dict:
    """
    Calculates the total expenses for a specific month and year.
    
    Parameters:
    - month: The month number (1-12)
    - year: The year (defaults to current year)
    
    Returns the total amount spent in that month.
    """
    try:
        expenses = await service.get_expenses()
        year = year or datetime.now().year
        
        monthly_expenses = [
            e for e in expenses 
            if e.date.month == month and e.date.year == year
        ]
        
        total = sum(float(e.amount) for e in monthly_expenses)
        
        return {
            "status": "success",
            "month": month,
            "year": year,
            "total_amount": f"${total:.2f}",
            "count": len(monthly_expenses)
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to calculate monthly total: {str(e)}"
        }


async def highest_spending_category_tool() -> dict:
    """
    Identifies the category with the highest total spending.
    
    Returns the category and the total amount spent in it.
    """
    try:
        expenses = await service.get_expenses()
        if not expenses:
            return {"status": "success", "message": "No expenses to analyze."}
            
        category_totals = {}
        for e in expenses:
            category_totals[e.category] = category_totals.get(e.category, 0) + float(e.amount)
            
        if not category_totals:
            return {"status": "success", "message": "No categories found."}
            
        highest_cat = max(category_totals, key=category_totals.get)
        
        return {
            "status": "success",
            "highest_category": highest_cat,
            "amount": f"${category_totals[highest_cat]:.2f}",
            "all_categories": {k: f"${v:.2f}" for k, v in category_totals.items()}
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to identify highest spending category: {str(e)}"
        }


async def percentage_of_category_tool(category: str) -> dict:
    """
    Calculates the percentage of total expenses spent on a specific category.
    
    Parameters:
    - category: The category name to analyze.
    
    Returns the percentage value.
    """
    try:
        expenses = await service.get_expenses()
        if not expenses:
            return {"status": "success", "message": "No expenses to analyze."}
            
        total_sum = sum(float(e.amount) for e in expenses)
        category_sum = sum(float(e.amount) for e in expenses if e.category.lower() == category.lower())
        
        if total_sum == 0:
            return {"status": "success", "percentage": "0.00%", "category": category}
            
        percentage = (category_sum / total_sum) * 100
        
        return {
            "status": "success",
            "category": category,
            "category_total": f"${category_sum:.2f}",
            "overall_total": f"${total_sum:.2f}",
            "percentage": f"{percentage:.2f}%"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to calculate percentage: {str(e)}"
        }


async def expenses_above_amount_tool(amount: float) -> dict:
    """
    Lists all expenses where the amount is greater than the specified value.
    
    Parameters:
    - amount: The minimum amount threshold.
    
    Returns a list of high-value expenses.
    """
    try:
        expenses = await service.get_expenses()
        high_value_expenses = [e for e in expenses if float(e.amount) > amount]
        
        formatted = []
        for e in high_value_expenses:
            formatted.append({
                "id": e.id,
                "category": e.category,
                "amount": f"${float(e.amount):.2f}",
                "date": e.date.strftime("%Y-%m-%d"),
                "description": e.description or "N/A"
            })
            
        return {
            "status": "success",
            "threshold": f"${amount:.2f}",
            "count": len(formatted),
            "expenses": formatted
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to filter expenses: {str(e)}"
        }