// app.js – uses backend /api/analyze, keeps your Tailwind + Font Awesome design.

const userInput = document.getElementById("userInput");
const analyzeBtn = document.getElementById("analyzeBtn");

const langTypeEl = document.getElementById("langType");
const translationEl = document.getElementById("translationResult");
const lexicalListEl = document.getElementById("lexicalList");
const frequencyTableEl = document.getElementById("frequencyTable");
const syntaxCardEl = document.getElementById("syntaxCard");
const syntaxMessageEl = document.getElementById("syntaxMessage");

function clearChildren(node) {
  while (node.firstChild) node.removeChild(node.firstChild);
}

async function callBackend(sentence) {
  const res = await fetch("http://127.0.0.1:5000/api/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sentence }),
  });
  if (!res.ok) throw new Error("Backend error: " + res.status);
  return res.json();
}

function originBadgeClass(origin) {
  const o = (origin || "").toLowerCase();
  if (o === "pidgin") return "bg-pidgin";
  if (o === "french") return "bg-french";
  if (o === "english") return "bg-english";
  return "bg-unknown";
}

function updateUI(data) {
  // Language type + translation
  langTypeEl.textContent = data.language_type || "---";
  translationEl.textContent = data.translation || "---";

  // Lexical analysis list
  clearChildren(lexicalListEl);
  (data.lexical_analysis || []).forEach((tok) => {
    const row = document.createElement("div");
    row.className =
      "flex justify-between border-b border-[#3d2d52] py-1 items-center";

    const left = document.createElement("span");
    left.innerHTML = `<b class="text-purple-400">${tok.lexeme}</b> <span class="text-xs text-gray-500">(${tok.type})</span>`;

    const badge = document.createElement("span");
    badge.className =
      "token-badge " + originBadgeClass(tok.origin || "Unknown");
    badge.textContent = tok.origin || "Unknown";

    row.appendChild(left);
    row.appendChild(badge);
    lexicalListEl.appendChild(row);
  });

  // Token frequency table
  clearChildren(frequencyTableEl);
  (data.token_frequency || []).forEach((item) => {
    const tr = document.createElement("tr");
    tr.className = "border-b border-[#3d2d52]";

    const tdWord = document.createElement("td");
    tdWord.className = "py-2 text-purple-300 font-mono";
    tdWord.textContent = item.lexeme;

    const tdCount = document.createElement("td");
    tdCount.className = "py-2 text-right";
    tdCount.textContent = item.count;

    tr.appendChild(tdWord);
    tr.appendChild(tdCount);
    frequencyTableEl.appendChild(tr);
  });

  // Syntactic status (LL(1))
  clearChildren(syntaxMessageEl);
  const synt = data.syntactic || {};
  const accepted = !!synt.accepted;

  syntaxCardEl.classList.remove("border-red-500", "border-green-500");
  syntaxCardEl.classList.add(accepted ? "border-green-500" : "border-red-500");

  const icon = document.createElement("i");
  icon.className =
    "fa-solid " +
    (accepted
      ? "fa-circle-check text-green-500 text-2xl"
      : "fa-circle-xmark text-red-500 text-2xl");

  const textWrapper = document.createElement("div");
  const title = document.createElement("b");
  title.className =
    (accepted ? "text-green-500" : "text-red-500") + " block";
  title.textContent = accepted ? "Accepted [cite: 56]" : "Rejected [cite: 56]";

  const msg = document.createElement("span");
  msg.className = "text-sm text-gray-400";
  msg.textContent =
    synt.message ||
    (accepted
      ? "Sentence conforms to the CFG rules for Urban Yaoundé Communication."
      : "Syntax Error: the parser cannot derive this string.");

  textWrapper.appendChild(title);
  textWrapper.appendChild(msg);

  syntaxMessageEl.appendChild(icon);
  syntaxMessageEl.appendChild(textWrapper);
}

// main handler
async function processAnalysis() {
  const sentence = userInput.value.trim();
  if (!sentence) {
    alert("Please enter an expression to analyze.");
    return;
  }

  const oldLabel = analyzeBtn.textContent;
  analyzeBtn.disabled = true;
  analyzeBtn.textContent = "Analyzing...";

  try {
    const data = await callBackend(sentence);
    updateUI(data);
  } catch (err) {
    console.error(err);
    alert("Error contacting backend. Check console.");
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.textContent = oldLabel;
  }
}

// Wire button
analyzeBtn.addEventListener("click", processAnalysis);

// Optional: run once on load with default text
window.addEventListener("DOMContentLoaded", () => {
  processAnalysis();
});
