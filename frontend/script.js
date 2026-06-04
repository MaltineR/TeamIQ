async function analyze() {
  const resultBox = document.getElementById("result");
  resultBox.textContent = "Analyzing...";

  const response = await fetch("http://127.0.0.1:8000/analyze", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      team_info: document.getElementById("teamInfo").value,
      project_info: document.getElementById("projectInfo").value,
      weekly_update: document.getElementById("weeklyUpdate").value
    })
  });

  const data = await response.json();
  resultBox.textContent = data.report;
}