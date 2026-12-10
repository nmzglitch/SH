const resultCard = document.getElementById("resultCard");
const heightValue = document.getElementById("heightValue");
const loader = document.getElementById("loader");

async function measureHeight() {

    const file =
        document.getElementById("imageInput").files[0];

    const knownHeight =
        document.getElementById("knownHeight").value;

    if (!file) {
        alert("Выберите изображение");
        return;
    }

    if (!knownHeight) {
        alert("Введите рост левого человека");
        return;
    }

    loader.style.display = "block";

    const formData = new FormData();

    formData.append(
        "image",
        file
    );

    formData.append(
        "known_height_cm",
        knownHeight
    );

    try {

        const response = await fetch(
            "/api/measure",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        loader.style.display = "none";

        if (!response.ok) {

            alert(
                data.detail ||
                "Ошибка сервера"
            );

            return;
        }

        resultCard.style.display =
            "block";

        heightValue.textContent =
            `${data.estimated_height_cm} см`;

        loadHistory();

    } catch (error) {

        loader.style.display = "none";

        console.error(error);

        alert(
            "Ошибка соединения с сервером"
        );
    }
}


async function loadHistory() {

    try {

        const response =
            await fetch(
                "/api/history"
            );

        const history =
            await response.json();

        const historyBody =
            document.getElementById(
                "historyBody"
            );

        historyBody.innerHTML = "";

        history.forEach(item => {

            const row =
                document.createElement(
                    "tr"
                );

            row.innerHTML = `
                <td>${item.id}</td>
                <td>${item.height_cm} см</td>
                <td>${item.created_at}</td>
            `;

            historyBody.appendChild(
                row
            );

        });

    } catch (error) {

        console.error(
            "Ошибка загрузки истории:",
            error
        );
    }
}


document.addEventListener(
    "DOMContentLoaded",
    loadHistory
);