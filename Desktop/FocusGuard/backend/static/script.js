let scores = [];
let labels = [];

const ctx = document.getElementById("chart").getContext("2d");

const chart = new Chart(ctx, {
    type: "line",
    data: {
        labels: labels,
        datasets: [{
            label: "Focus Score",
            data: scores,
            borderWidth: 2
        }]
    }
});

async function loadStatus() {
    try {
        const res = await fetch("/status");
        const data = await res.json();

        document.getElementById("status").innerText = "📊 Status: " + data.status;
        document.getElementById("score").innerText = "🔥 Score: " + data.score;
        document.getElementById("face").innerText = "👤 Face: " + data.face_detected;
        document.getElementById("focus_time").innerText ="⏱️ Focus Time: " + data.focus_time + " sec";
        document.getElementById("distraction_time").innerText ="⚠️ Distraction Time: " + data.distraction_time + " sec";

        // Graph update
        const time = new Date().toLocaleTimeString();

        labels.push(time);
        scores.push(data.score);

        if (labels.length > 10) {
            labels.shift();
            scores.shift();
        }

        chart.update();

    } catch (err) {
        console.log("Error:", err);
    }
}

loadStatus();
setInterval(loadStatus, 2000);