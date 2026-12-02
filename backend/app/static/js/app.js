const resultCard = document.getElementById("resultCard");
const heightValue = document.getElementById("heightValue");
const loader = document.getElementById("loader");

async function measureHeight() {

    const file =
        document.getElementById("imageInput").files[0];

    if (!file) {
        alert("Выберите изображение");
        return;
    }

    loader.style.display = "block";

    const formData = new FormData();

    formData.append("image", file);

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

        resultCard.style.display = "block";

        heightValue.textContent =
            data.height_cm + " см";

        loadHistory();

    } catch (error) {

        loader.style.display = "none";

        alert("Ошибка");
    }
}