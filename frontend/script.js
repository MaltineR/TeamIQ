async function analyzeProject() {
  const resultBox = document.getElementById("result");
  resultBox.textContent = "Analyzing...";

  try {
    const response = await fetch("http://localhost:8000/analyze", {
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

    if (!response.ok) {
      resultBox.textContent = "Error: " + JSON.stringify(data, null, 2);
      return;
    }

    resultBox.textContent = data.report;
  } catch (error) {
    resultBox.textContent = "Frontend error: " + error.message;
  }
}