async function summarizeText() {
  const text = document.getElementById("inputText").value;
  const res = await fetch("http://127.0.0.1:5000/summarize", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  });
  const data = await res.json();
  document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}

async function classifyText() {
  const text = document.getElementById("inputText").value;
  const res = await fetch("http://127.0.0.1:5000/classify", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  });
  const data = await res.json();
  document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}
