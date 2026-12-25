const token = document.querySelector('meta[name="csrf-token"]').content;

document.querySelectorAll(".task").forEach((box) => {
    box.addEventListener("change", async () => {
        try {
            const response = await fetch(`/api/tasks/${box.dataset.id}`, {
                method: "PATCH",
                headers: { "Content-Type": "application/json", "X-CSRFToken": token },
                body: JSON.stringify({ done: box.checked }),
            });
            if (!response.ok) throw new Error();
            const data = await response.json();
            document.getElementById("progress").textContent =
                `${data.completed} of ${data.total} tasks done`;
        } catch {
            box.checked = !box.checked;
            alert("Could not save. Please try again.");
        }
    });
});