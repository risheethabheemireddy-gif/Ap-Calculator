const $ = (id) => document.getElementById(id);

// Client-side validation: returns the request body, or throws a readable message
function readInputs() {
  const [n, a, l] = ["n", "a", "l"].map((id) => {
    const text = $(id).value.trim();
    return text === "" ? NaN : Number(text);
  });
  if (!Number.isInteger(n) || n <= 0) throw new Error("Enter n as a positive whole number.");
  if (!Number.isFinite(a) || !Number.isFinite(l)) throw new Error("Enter valid numbers for a and l.");
  return { n, a, l };
}

// One place for all server communication
async function api(url, options) {
  let response;
  try {
    response = await fetch(url, options);
  } catch {
    throw new Error("Cannot reach the server. Check that app.py is running.");
  }
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

// textContent (not innerHTML) keeps output safe from injected markup
function addLine(parent, tag, text) {
  const element = document.createElement(tag);
  element.textContent = text;
  parent.appendChild(element);
}

function showError(error) {
  $("result").replaceChildren();
  addLine($("result"), "p", error.message);
  $("result").firstChild.className = "error";
}

async function loadHistory() {
  const rows = await api("/api/history");
  const body = $("history").tBodies[0];
  body.replaceChildren();
  for (const r of rows) {
    const tr = body.insertRow();
    [r.id, r.num_terms, r.first_term, r.last_term, r.ap_sum, r.created_at]
      .forEach((value) => addLine(tr, "td", value));
  }
  $("history").hidden = false;
}

$("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    const data = await api("/api/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(readInputs()),
    });
    const box = $("result");
    box.replaceChildren();
    addLine(box, "h2", `Sum = ${data.sum}`);
    data.steps.forEach((step) => addLine(box, "p", step));
    addLine(box, "p", `Saved to database as record ${data.id}.`);
    if (!$("history").hidden) await loadHistory();
  } catch (error) {
    showError(error);
  }
});

$("show").addEventListener("click", () => loadHistory().catch(showError));
