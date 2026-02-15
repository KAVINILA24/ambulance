function openModal() {
  document.getElementById("modal").style.display = "flex";
}

function closeModal() {
  document.getElementById("modal").style.display = "none";
}

function showEmailForm() {
  document.getElementById("providerButtons").style.display = "none";
  document.getElementById("emailForm").style.display = "block";
  document.getElementById("formTitle").innerText = "Login with Email";
  document.getElementById("formSubtitle").innerText =
    "Enter your email and password";
}

function login(e) {
  e.preventDefault();
  window.location.href = "dashboard.html";
}
