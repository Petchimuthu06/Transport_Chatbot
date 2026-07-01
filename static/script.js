// ================================
// LIVE FAQ SEARCH
// ================================

function searchFAQ() {

    let input = document.getElementById("searchInput").value.toLowerCase();

    let items = document.getElementsByClassName("faq-item");

    for (let i = 0; i < items.length; i++) {

        let question = items[i].innerText.toLowerCase();

        if (question.includes(input)) {

            items[i].style.display = "block";

        } else {

            items[i].style.display = "none";

        }
    }
}


// ================================
// FAQ ACCORDION
// ================================
function showAnswer(id) {

    let panel = document.getElementById("answer" + id);

    // Hide if already open
    if (panel.style.display === "block") {
        panel.style.display = "none";
        return;
    }

    // Hide all other panels
    let panels = document.getElementsByClassName("panel");
    for (let i = 0; i < panels.length; i++) {
        panels[i].style.display = "none";
    }

    // Show loading message
    panel.style.display = "block";
    panel.innerHTML = "<b>Loading...</b>";

    // Fetch answer from Flask
    fetch("/answer/" + id)
        .then(response => response.json())
        .then(data => {
            panel.innerHTML =
                "<strong>Answer:</strong><br><br>" +
                data.answer;
        })
        .catch(error => {
            console.error(error);
            panel.innerHTML =
                "<span style='color:red;'>Error loading answer.</span>";
        });
}



// ================================
// CHATBOT
// ================================

function askQuestion() {

    let question = document.getElementById("userQuestion").value.trim();

    if (question === "") {

        alert("Please enter your question.");

        return;

    }

    let answerBox = document.getElementById("chatAnswer");

    answerBox.style.display = "block";

    answerBox.innerHTML = "⏳ Searching...";

    let formData = new FormData();

    formData.append("vehicle", vehicle);

    formData.append("category", category);

    formData.append("question", question);

    fetch("/ask", {

        method: "POST",

        body: formData

    })

    .then(response => response.json())

    .then(data => {

        answerBox.innerHTML =

        "<h3>💬 Response</h3><br>" +

        data.answer;

        answerBox.scrollIntoView({

            behavior: "smooth"

        });

    });

}



// ================================
// ENTER KEY SUPPORT
// ================================

document.addEventListener("DOMContentLoaded", function () {

    let input = document.getElementById("userQuestion");

    if (input) {

        input.addEventListener("keypress", function (e) {

            if (e.key === "Enter") {

                e.preventDefault();

                askQuestion();

            }

        });

    }

});



// ================================
// AUTO FOCUS
// ================================

window.onload = function () {

    let search = document.getElementById("searchInput");

    if (search) {

        search.focus();

    }

};