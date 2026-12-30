// ==========================================
// script.js  ->  Calls the backend API from the frontend
// ==========================================

// Address of the backend
//                     "http://127.0.0.1:8000/books";
//const API_URL = "https://book-traker.onrender.com/books";
const API_URL = "/books";


// Remembers which book is being edited (null means adding a new book)
let editingId = null;


// ---------- 1. Load all books and show them in the table (GET) ----------
async function loadBooks() {
    const response = await fetch(API_URL);
    const books = await response.json();

    const table = document.getElementById("book-table");
    table.innerHTML = "";   // clear the old rows

    // Show the total number of books
    document.getElementById("total").innerText = books.length + " books";

    // No books yet
    if (books.length === 0) {
        table.innerHTML = `
            <tr>
                <td colspan="5" class="text-center text-muted py-4">
                    No books yet. Add one using the form above.
                </td>
            </tr>
        `;
        return;
    }

    for (const b of books) {
        const action = b.status === "Available" ? "borrow" : "return";
        table.innerHTML += `
            <tr>
                <td>${b.book_id}</td>
                <td>${b.title}</td>
                <td>${b.author}</td>
                <td><span class="badge ${getBadgeColor(b.status)}">${b.status}</span></td>
                <td class="text-nowrap">
                    <button class="btn btn-info btn-sm" onclick="changeStatus(${b.book_id}, '${action}')">${action === "borrow" ? "Borrow" : "Return"}</button>
                    <button class="btn btn-warning btn-sm" onclick="editBook(${b.book_id})">Edit</button>
                    <button class="btn btn-danger btn-sm" onclick="deleteBook(${b.book_id})">Delete</button>
                </td>
            </tr>
        `;
    }
}


// ---------- 2. Form submit -> Add (POST) or Update (PATCH) ----------
document.getElementById("book-form").addEventListener("submit", async function (event) {
    event.preventDefault();   // stop the page from reloading

    // Build an object from the form data
    const data = {
        title: document.getElementById("title").value,
        author: document.getElementById("author").value,
    };

    const url = editingId === null ? API_URL : `${API_URL}/${editingId}`;
    const response = await fetch(url, {
        method: editingId === null ? "POST" : "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
    });

    if (response.ok) {
        showMessage(editingId === null ? "Book added!" : "Book updated!", "success");
        resetForm();
        loadBooks();
    } else {
        const error = await response.json();
        showMessage("Error: " + getErrorText(error), "danger");
    }
});


// ---------- 2b. Find an existing book by ID (GET /books/{id}) ----------
document.getElementById("find-form").addEventListener("submit", async function (event) {
    event.preventDefault();

    const id = document.getElementById("find-id").value;
    const box = document.getElementById("find-result");
    const response = await fetch(`${API_URL}/${id}`);

    if (!response.ok) {
        const error = await response.json();
        box.className = "mt-3 alert alert-danger";
        box.innerText = getErrorText(error);
        return;
    }

    const b = await response.json();
    box.className = "mt-3 alert alert-light border";
    box.innerHTML = `
        <strong>${b.title}</strong> (ID ${b.book_id}) &mdash; ${b.author}
        <span class="badge ${getBadgeColor(b.status)}">${b.status}</span>
    `;
});


// ---------- 3. Edit button -> fill the form with the book's data ----------
async function editBook(id) {
    const response = await fetch(`${API_URL}/${id}`);
    const b = await response.json();

    document.getElementById("title").value = b.title;
    document.getElementById("author").value = b.author;

    editingId = id;
    document.getElementById("form-title").innerText = "Edit Book (ID " + id + ")";
    document.getElementById("submit-btn").innerText = "Update Book";
    document.getElementById("submit-btn").className = "btn btn-success";
    document.getElementById("cancel-btn").classList.remove("d-none");

    window.scrollTo({ top: 0, behavior: "smooth" });   // scroll up to the form
}


// ---------- 4. Borrow / Return (PATCH) ----------
async function changeStatus(id, action) {
    const response = await fetch(`${API_URL}/${id}/${action}`, { method: "PATCH" });

    if (response.ok) {
        showMessage(action === "borrow" ? "Book borrowed!" : "Book returned!", "success");
        loadBooks();
    } else {
        const error = await response.json();
        showMessage("Error: " + getErrorText(error), "danger");
    }
}


// ---------- 5. Delete (DELETE) ----------
async function deleteBook(id) {
    if (!confirm("Delete book with ID " + id + "?")) return;

    const response = await fetch(`${API_URL}/${id}`, { method: "DELETE" });

    if (response.ok) {
        showMessage("Book deleted!", "success");
        loadBooks();
    } else {
        const error = await response.json();
        showMessage("Error: " + getErrorText(error), "danger");
    }
}


// ---------- Small helper functions ----------

// Clear the form and go back to "Add" mode
function resetForm() {
    document.getElementById("book-form").reset();
    editingId = null;
    document.getElementById("form-title").innerText = "Add New Book";
    document.getElementById("submit-btn").innerText = "Add Book";
    document.getElementById("submit-btn").className = "btn btn-primary";
    document.getElementById("cancel-btn").classList.add("d-none");
}

// Show a Bootstrap alert at the top. type = "success" (green) or "danger" (red)
function showMessage(text, type) {
    const message = document.getElementById("message");
    message.innerText = text;
    message.className = "alert alert-" + type;

    // Hide the message after 3 seconds
    setTimeout(() => message.classList.add("d-none"), 3000);
}

// Pick a badge color for each status
function getBadgeColor(status) {
    return status === "Available" ? "bg-success" : "bg-danger";
}

// Turn a FastAPI error into simple text
function getErrorText(error) {
    if (typeof error.detail === "string") return error.detail;
    return error.detail.map(e => e.loc[e.loc.length - 1] + ": " + e.msg).join(", ");
}


// Load the book list as soon as the page opens
loadBooks();
