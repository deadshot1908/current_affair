document.addEventListener("DOMContentLoaded", function () {

    /* ------------------------------
       PRACTICE MENU TOGGLE
    ------------------------------ */

    document.querySelectorAll(".practice-btn").forEach(btn => {
        btn.addEventListener("click", function () {
            const card = this.closest(".news-card");
            const menu = card.querySelector(".practice-menu");

            // Close other open menus
            document.querySelectorAll(".practice-menu").forEach(m => {
                if (m !== menu) m.classList.add("hidden");
            });

            menu.classList.toggle("hidden");
        });
    });

    /* ------------------------------
       MCQ BUTTON CLICK
    ------------------------------ */

    document.querySelectorAll(".mcq-btn").forEach(btn => {
        btn.addEventListener("click", function () {
            const card = this.closest(".news-card");
            const practiceBtn = card.querySelector(".practice-btn");

            const prid = practiceBtn.dataset.prid;
            const lang = practiceBtn.dataset.lang;

            fetch(`/practice/mcq/?prid=${prid}&lang=${lang}`)
                .then(res => res.json())
                .then(data => {
                    renderMCQs(data.questions);
                })
                .catch(err => {
                    console.error("MCQ fetch error:", err);
                });
        });
    });

    /* ------------------------------
       ONE WORD BUTTON CLICK
    ------------------------------ */

    document.querySelectorAll(".oneword-btn").forEach(btn => {
        btn.addEventListener("click", function () {
            const card = this.closest(".news-card");
            const practiceBtn = card.querySelector(".practice-btn");

            const prid = practiceBtn.dataset.prid;
            const lang = practiceBtn.dataset.lang;

            fetch(`/practice/one-word/?prid=${prid}&lang=${lang}`)
                .then(res => res.json())
                .then(data => {
                    renderOneWord(data.questions);
                })
                .catch(err => {
                    console.error("One-word fetch error:", err);
                });
        });
    });

});


/* =====================================================
   MCQ RENDERING & VALIDATION
===================================================== */

function renderMCQs(questions) {
    const container = document.getElementById("practiceContent");
    container.innerHTML = "";

    if (!questions || questions.length === 0) {
        container.innerHTML = "<p>No practice questions available.</p>";
        openPractice();
        return;
    }

    questions.forEach((q, index) => {
        let html = `
            <div class="practice-question">
                <h4>${index + 1}. ${q.question}</h4>
        `;

        for (let key in q.options) {
            html += `
                <label>
                    <input type="radio" name="q${q.id}" value="${key}">
                    ${key}. ${q.options[key]}
                </label><br>
            `;
        }

        html += `
                <button onclick="checkMCQ(${q.id}, '${q.correct_option}', '${escapeQuotes(q.explanation)}')">
                    Submit
                </button>
                <div id="result-${q.id}" class="result"></div>
            </div>
            <hr>
        `;

        container.innerHTML += html;
    });

    openPractice();
}

function checkMCQ(id, correct, explanation) {
    const selected = document.querySelector(`input[name="q${id}"]:checked`);
    const result = document.getElementById(`result-${id}`);

    if (!selected) {
        result.innerHTML = "⚠️ Please select an option";
        return;
    }

    if (selected.value === correct) {
        result.innerHTML = `✅ Correct<br>${explanation}`;
    } else {
        result.innerHTML = `❌ Incorrect<br>${explanation}`;
    }
}


/* =====================================================
   ONE WORD RENDERING & VALIDATION
===================================================== */

function renderOneWord(questions) {
    const container = document.getElementById("practiceContent");
    container.innerHTML = "";

    if (!questions || questions.length === 0) {
        container.innerHTML = "<p>No practice questions available.</p>";
        openPractice();
        return;
    }

    questions.forEach((q, index) => {
        container.innerHTML += `
            <div class="practice-question">
                <h4>${index + 1}. ${q.question}</h4>
                <input type="text" id="ans-${q.id}">
                <button onclick="checkOneWord(${q.id}, '${escapeQuotes(q.answer)}')">
                    Submit
                </button>
                <div id="result-${q.id}" class="result"></div>
            </div>
            <hr>
        `;
    });

    openPractice();
}

function checkOneWord(id, correct) {
    const user = document.getElementById(`ans-${id}`).value;
    const result = document.getElementById(`result-${id}`);

    if (normalize(user) === normalize(correct)) {
        result.innerHTML = "✅ Correct";
    } else {
        result.innerHTML = `❌ Incorrect (Answer: ${correct})`;
    }
}


/* =====================================================
   MODAL CONTROLS
===================================================== */

function openPractice() {
    document.getElementById("practiceModal").classList.remove("hidden");
}

function closePractice() {
    document.getElementById("practiceModal").classList.add("hidden");
}


/* =====================================================
   UTILITIES
===================================================== */

function normalize(text) {
    return text.trim().toLowerCase();
}

// Prevent JS breaking due to quotes in explanations
function escapeQuotes(text) {
    return text.replace(/'/g, "\\'");
}
