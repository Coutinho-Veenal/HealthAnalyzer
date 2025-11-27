document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("health-form");
    const graph = document.getElementById("graph");

    form.addEventListener("submit", (event) => {
        event.preventDefault(); 

        const formData = new FormData(form);

        fetch("/analyze", {
            method: "POST",
            body: formData,
        })
        .then(res => res.json())
        .then(data => {
            graph.src = data.graph + "?t=" + new Date().getTime();
            graph.style.display = "block";
        });
    });
});
