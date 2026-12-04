
document.addEventListener("DOMContentLoaded", function () {

    // File upload interaction
    const fileInput = document.getElementById("study_material");
    const fileTitle = document.getElementById("file-title");
    const fileDescription = document.getElementById("file-description");

    fileInput.addEventListener("change", function () {

        if (fileInput.files.length > 0) {
            const file = fileInput.files[0];

            fileTitle.textContent = file.name;
            fileDescription.textContent = "Your study material is selected!";

            document.querySelector(".upload-area").style.borderColor = "#ec4899";
            document.querySelector(".upload-area").style.background = "#fce7f3";
        }

    });

    // Generate button loading animation
    const questionForm = document.getElementById("questionForm");
    const generateBtn = document.getElementById("generateBtn");

    questionForm.addEventListener("submit", function (event) {

        if (!questionForm.checkValidity()) {
            return;
        }

        generateBtn.disabled = true;

        generateBtn.innerHTML = `
            <i class="fa-solid fa-spinner fa-spin"></i>
            Generating Your Question Paper...
        `;

    });

    console.log("QuestionAI pink theme loaded successfully!");

});
