document.getElementById("matchForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const formData = new FormData(e.target);

  const res = await fetch("http://127.0.0.1:5000/match", {
    method: "POST",
    body: formData
  });

  const data = await res.json();

  document.getElementById("result").innerHTML = `
    <h3>Match Score: ${data.match_score}%</h3>
    <h3>Shortlist Chance: ${data.shortlist_chance}%</h3>

    <b>Matched Skills</b>
    <ul>${data.matched_skills.map(s => `<li>${s}</li>`).join("")}</ul>

    <b>Skills to Improve</b>
    <ul>${data.missing_skills.map(s => `<li>${s}</li>`).join("")}</ul>
  `;
});
