// Prevent double form submission
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("quiz-form");
    const btn = document.getElementById("submit-btn");

    if (form && btn) {
        form.addEventListener("submit", (e) => {
            const selected = form.querySelector('input[name="option"]:checked');
            if (!selected) {
                e.preventDefault();
                showAlert("Please select an answer!");
                return;
            }
            btn.disabled = true;
            btn.textContent = "Loading...";
        });
    }

    // Animate cards on load
    const cards = document.querySelectorAll(".card");
    cards.forEach((card, i) => {
        card.style.opacity = "0";
        card.style.transform = "translateY(20px)";
        card.style.transition = `opacity 0.4s ease ${i * 0.1}s, transform 0.4s ease ${i * 0.1}s`;
        setTimeout(() => {
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";
        }, 50);
    });
});

function showAlert(msg) {
    const existing = document.querySelector(".custom-alert");
    if (existing) existing.remove();

    const alert = document.createElement("div");
    alert.className = "custom-alert";
    alert.textContent = msg;
    alert.style.cssText = `
        position: fixed; top: 20px; left: 50%; transform: translateX(-50%);
        background: #ef4444; color: white; padding: 12px 24px;
        border-radius: 10px; font-weight: 600; z-index: 9999;
        box-shadow: 0 8px 24px rgba(239,68,68,0.4);
        animation: slideDown 0.3s ease;
    `;
    document.body.appendChild(alert);
    setTimeout(() => alert.remove(), 2500);
}