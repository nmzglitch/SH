console.log("APP JS LOADED");

const uploadBtn =
document.getElementById("uploadBtn");

const imageInput =
document.getElementById("imageInput");

const previewImage =
document.getElementById("previewImage");

const resultDiv =
document.getElementById("result");

imageInput.addEventListener(
    "change",
    () => {

        const file =
        imageInput.files[0];

        if (!file) return;

        previewImage.src =
        URL.createObjectURL(file);

        previewImage.style.display =
        "block";
    }
);

uploadBtn.addEventListener(
    "click",
    async () => {

        const file =
        imageInput.files[0];

        if (!file) {

            alert(
                "Выберите фотографию"
            );

            return;
        }

        const formData =
        new FormData();

        formData.append(
            "image",
            file
        );

        try {

            const response =
            await fetch(
                "/api/measure",
                {
                    method: "POST",
                    body: formData
                }
            );

            const data =
            await response.json();

            if (!response.ok) {

                resultDiv.innerHTML =
                `
                <div class="error">
                    ${data.detail}
                </div>
                `;

                return;
            }

            resultDiv.innerHTML =
            `
            <div class="result-card">
                <h2>Результат</h2>

                <p class="result-value">
                    ${data.height_cm} см
                </p>
            </div>
            `;

        } catch (error) {

            console.error(error);

            resultDiv.innerHTML =
            `
            <div class="error">
                Ошибка соединения с сервером
            </div>
            `;
        }
    }
);