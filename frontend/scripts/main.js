import ApiService from "../services/apiService.js";

const expenseList = document.getElementById("logList"); // Renamed from logList
const addExpenseBtn = document.getElementById("addExpenseBtn"); // Renamed from addLogBtn
const expenseModal = document.getElementById("expenseModal"); // Renamed from logModal
const closeModalBtn = document.getElementById("closeModalBtn");
const expenseForm = document.getElementById("expenseForm"); // Renamed from logForm
const modalTitle = document.getElementById("modalTitle");
const deleteConfirmModal = document.getElementById("deleteConfirmModal");
const confirmDeleteBtn = document.getElementById("confirmDeleteBtn");
const cancelDeleteBtn = document.getElementById("cancelDeleteBtn");

let expenseToDeleteId = null; // Renamed from logToDeleteId

let editExpenseId = ""; // Renamed from editLogId
document.addEventListener("DOMContentLoaded", () => {
  loadExpenses(); // Renamed from loadLogs
});

async function loadExpenses() { // Renamed from loadLogs
  try {
    const expenses = await ApiService.get("/expenses/"); // Updated endpoint
    renderExpenses(expenses); // Renamed from renderLogs
  } catch (error) {
    console.error("Error fetching family expenses:", error); // Updated error message
    expenseList.innerHTML = `<p class="error-text">Failed to load family expenses.</p>`; // Updated message
  }
}

function renderExpenses(expenses = []) { // Renamed from renderLogs
  if (!expenses.length) {
    expenseList.innerHTML = `<p>No family expenses found. Add a new one!</p>`; // Updated message
    return;
  }

  expenseList.innerHTML = expenses
    .map(
      (expense) => `
        <div class="expense-card">
          <div class="expense-info">
            <h3>Category: ${escapeHtml(expense.category)}</h3>
            <p><strong>Amount:</strong> $${escapeHtml(expense.amount)}</p>
            <p><strong>Date:</strong> ${escapeHtml(new Date(expense.date).toLocaleDateString())}</p>
            <p><strong>Description:</strong> ${escapeHtml(expense.description || "N/A")}</p>
            <p><strong>Payer:</strong> ${escapeHtml(expense.payer || "N/A")}</p>
            <p><strong>Payment Method:</strong> ${escapeHtml(expense.payment_method || "N/A")}</p>
          </div>
          <div class="expense-actions">
            <button
              class="btn-edit"
              data-action="edit"
              data-id="${expense.id}"
              data-category="${escapeHtml(expense.category)}"
              data-amount="${escapeHtml(expense.amount)}"
              data-date="${escapeHtml(expense.date)}"
              data-description="${escapeHtml(expense.description || "")}"
              data-payer="${escapeHtml(expense.payer || "")}"
              data-payment_method="${escapeHtml(expense.payment_method || "")}"
            >
              <i class="fa-solid fa-pen"></i>
            </button>
            <button
              class="btn-delete"
              data-action="delete"
              data-id="${expense.id}"
            >
              <i class="fa-solid fa-trash"></i>
            </button>
          </div>
        </div>
      `
    )
    .join("");
}

addExpenseBtn.addEventListener("click", () => openExpenseModal()); // Renamed
closeModalBtn.addEventListener("click", () => closeExpenseModal()); // Renamed
cancelDeleteBtn.addEventListener("click", () => closeDeleteConfirmModal());
confirmDeleteBtn.addEventListener("click", () => {
  if (expenseToDeleteId) {
    deleteExpense(expenseToDeleteId); // Renamed
    closeDeleteConfirmModal();
  }
});

function openExpenseModal(expense = null) { // Renamed
  expenseModal.style.display = "flex"; // Renamed
  if (expense) {
    modalTitle.textContent = "Edit Expense";
    document.getElementById("category").value = expense.category;
    document.getElementById("amount").value = expense.amount;
    document.getElementById("date").value = expense.date.split("T")[0];
    document.getElementById("description").value = expense.description;
    document.getElementById("payer").value = expense.payer;
    document.getElementById("payment_method").value = expense.payment_method;
    editExpenseId = expense.id; // Renamed
  } else {
    modalTitle.textContent = "Add New Expense";
    expenseForm.reset(); // Renamed
    editExpenseId = null; // Renamed
  }
}

function closeExpenseModal() { // Renamed
  expenseModal.style.display = "none"; // Renamed
  editExpenseId = null; // Renamed
}

function openDeleteConfirmModal(expenseId) { // Renamed
  expenseToDeleteId = expenseId; // Renamed
  deleteConfirmModal.style.display = "flex";
}

function closeDeleteConfirmModal() {
  deleteConfirmModal.style.display = "none";
  expenseToDeleteId = null; // Renamed
}

expenseForm.addEventListener("submit", async (e) => { // Renamed
  e.preventDefault();
  const expenseData = {
    id: editExpenseId, // Renamed
    category: expenseForm.category.value,
    amount: parseFloat(expenseForm.amount.value),
    date: new Date(expenseForm.date.value).toISOString(),
    description: expenseForm.description.value || null,
    payer: expenseForm.payer.value || null,
    payment_method: expenseForm.payment_method.value || null,
  };

  try {
    if (editExpenseId) { // Renamed
      await ApiService.put(`/expenses/${editExpenseId}`, expenseData); // Updated endpoint
    } else {
      await ApiService.post("/expenses/", expenseData); // Updated endpoint
    }
    closeExpenseModal(); // Renamed
    loadExpenses(); // Renamed
  } catch (error) {
    console.error("Error saving expense:", error); // Updated error message
  }
});

async function deleteExpense(id) { // Renamed
  try {
    await ApiService.delete(`/expenses/${id}`); // Updated endpoint
    loadExpenses(); // Renamed
  } catch (error) {
    console.error("Error deleting expense:", error); // Updated error message
  }
}

window.onclick = function (event) {
  if (event.target === expenseModal || event.target === deleteConfirmModal) { // Renamed
    closeExpenseModal(); // Renamed
    closeDeleteConfirmModal();
  }
};

function escapeHtml(str = "") {
  return String(str)
    .replaceAll("&", "&")
    .replaceAll("<", "<")
    .replaceAll(">", ">");
}


expenseList.addEventListener("click", (e) => { // Renamed
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const action = btn.dataset.action;
  const id = btn.dataset.id;

  if (action === "edit") {
    const data = {
      id: btn.dataset.id || "",
      category: btn.dataset.category || "",
      amount: parseFloat(btn.dataset.amount) || 0,
      date: btn.dataset.date || "",
      description: btn.dataset.description || "",
      payer: btn.dataset.payer || "",
      payment_method: btn.dataset.payment_method || "",
    };
    openExpenseModal(data); // Renamed
  } else if (action === "delete") {
    openDeleteConfirmModal(id);
  }
});
