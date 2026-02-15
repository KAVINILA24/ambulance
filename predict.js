document.getElementById("predictionForm").addEventListener("submit", async function(e) {
  e.preventDefault();

  const data = {
    distance_km: parseFloat(document.getElementById("distance").value),
    traffic_level: document.getElementById("traffic").value,
    weather: document.getElementById("weather").value,
    time_of_day: document.getElementById("time").value,
    day_of_week: document.getElementById("day").value,
    ambulance_availability: parseInt(document.getElementById("availability").value)
  };

  const response = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(data)
  });

  const result = await response.json();

  document.getElementById("result").innerText =
    "🚑 Estimated Response Time: " + result.predicted_response_time + " minutes";
});
