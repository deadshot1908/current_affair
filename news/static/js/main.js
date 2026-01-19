let isHindi = false;

// Language toggle
document.getElementById("langToggle").addEventListener("click", function () {
    isHindi = !isHindi;

    document.querySelectorAll(".summary").forEach(el => {
        el.innerText = isHindi ? el.dataset.hi : el.dataset.en;
    });
});

// Practice dropdown toggle
function togglePractice(btn) {
    const menu = btn.parentElement.nextElementSibling;
    menu.classList.toggle("hidden");
}
