const btn = document.getElementById("captureBtn");
const toast = document.getElementById("toast");
const countEl = document.getElementById("count");

btn.addEventListener("click", () => {
    fetch("/capture", { method: "POST" })
        .then(res => res.json())
        .then(data => {
            if (data.status === "success") {
                toast.style.display = "block";
                countEl.innerText = parseInt(countEl.innerText) + data.files.length;
                setTimeout(() => location.reload(), 800);
            }
        });
});

function toggleTheme() {
    document.body.classList.toggle("dark");
}
