const modelsByBrand = JSON.parse(document.getElementById("models-data").textContent);
const brandSelect = document.getElementById("brand");
const modelSelect = document.getElementById("model");
const form = document.querySelector(".form-panel");
const clearButton = document.getElementById("clear-form");

function updateModels(selectedModel = "") {
    const models = modelsByBrand[brandSelect.value] || [];
    const placeholder = new Option("Select model", "", !selectedModel, !selectedModel);
    placeholder.disabled = true;
    modelSelect.replaceChildren(placeholder);
    models.forEach(model => {
        modelSelect.add(new Option(model, model, false, model === selectedModel));
    });
    modelSelect.disabled = models.length === 0;
}

brandSelect.addEventListener("change", () => updateModels());
updateModels(modelSelect.value);

clearButton.addEventListener("click", () => {
    form.querySelectorAll("input").forEach(input => {
        input.value = "";
    });

    form.querySelectorAll("select").forEach(select => {
        select.selectedIndex = 0;
    });

    updateModels();
});
