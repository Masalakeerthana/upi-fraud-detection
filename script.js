/* ======================
   API CONFIG
====================== */
const API_BASE = "http://127.0.0.1:5000";

/* ======================
   SCROLL
====================== */
function scrollToDetect() {
  document.getElementById("detect").scrollIntoView({ behavior: "smooth" });
}

function scrollToSection(id) {
  document.getElementById(id).scrollIntoView({ behavior: "smooth" });
}

/* ======================
   TABS
====================== */
function showTab(tabId, btn) {
  document.querySelectorAll(".panel").forEach(p => p.classList.add("hidden"));
  document.getElementById(tabId).classList.remove("hidden");

  document.querySelectorAll(".tabs button").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");

  hideResult();
}

/* ======================
   RESULT UI
====================== */
function showLoading() {
  const box = document.getElementById("result");
  box.classList.remove("hidden");
  box.style.background = "#ecfeff";
  box.innerHTML = `
    <p><b>⏳ Analyzing transaction...</b></p>
    <p>Please wait while AI evaluates risk.</p>
  `;
}

function renderResult(id, data) {
  const box = document.getElementById(id);
  box.classList.remove("hidden");

  box.innerHTML = `
    <h3>${data.result}</h3>
    <p><b>Risk Level:</b> ${data.risk_level}</p>
    <p><b>Confidence Score:</b> ${data.score}</p>
    <ul>
      ${data.summary.map(item => `<li>${item}</li>`).join("")}
    </ul>
  `;

  box.style.background =
    data.result.toLowerCase().includes("safe")
      ? "#ecfdf5"
      : "#fff1f2";
}

function hideResult() {
  const box = document.getElementById("result");
  box.classList.add("hidden");
  box.innerHTML = "";
}

/* ======================
   UPI CHECK
====================== */
async function checkUPI() {
  if (!upi_id.value || !upi_amount.value || !upi_location.value || !upi_device.value) {
    renderResult("result", {
      result: "❌ Please fill all required details",
      risk_level: "N/A",
      score: "N/A",
      summary: [
        "UPI ID is missing",
        "Amount is required",
        "Location or device not provided"
      ]
    });
    return;
  }

  showLoading();

  try {
    const res = await fetch(`${API_BASE}/predict/upi`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        upi_id: upi_id.value,
        amount: upi_amount.value,
        location: upi_location.value,
        device: upi_device.value
      })
    });

    const data = await res.json();
    renderResult("result", data);
  } catch (err) {
    renderResult("result", {
      result: "❌ Server Error",
      risk_level: "Unknown",
      score: "N/A",
      summary: ["Unable to reach AI service"]
    });
  }
}

/* ======================
   CARD CHECK
====================== */
async function checkCard() {
  if (!card_number.value || !card_amount.value || !card_location.value || !card_device.value) {
    renderResult("result", {
      result: "❌ Please fill all required details",
      risk_level: "N/A",
      score: "N/A",
      summary: ["Incomplete credit card input"]
    });
    return;
  }

  showLoading();

  try {
    const res = await fetch(`${API_BASE}/predict/card`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        card_number: card_number.value,
        amount: card_amount.value,
        location: card_location.value,
        device: card_device.value
      })
    });

    const data = await res.json();
    renderResult("result", data);
  } catch {
    renderResult("result", {
      result: "❌ Server Error",
      risk_level: "Unknown",
      score: "N/A",
      summary: ["AI service unavailable"]
    });
  }
}

/* ======================
   QR CHECK
====================== */
async function checkQR() {
  const formData = new FormData();

  if (qr_file.files.length > 0) {
    formData.append("file", qr_file.files[0]);
  }
  if (qr_url.value.trim()) {
    formData.append("url", qr_url.value.trim());
  }

  if (![...formData.keys()].length) {
    renderResult("result", {
      result: "❌ Please upload QR image or paste URL",
      risk_level: "N/A",
      score: "N/A",
      summary: ["No QR data provided"]
    });
    return;
  }

  showLoading();

  try {
    const res = await fetch(`${API_BASE}/predict/qr`, {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    renderResult("result", data);
  } catch {
    renderResult("result", {
      result: "❌ Server Error",
      risk_level: "Unknown",
      score: "N/A",
      summary: ["QR analysis failed"]
    });
  }
}

/* =====================
   TYPEWRITER EFFECT
===================== */

document.addEventListener("DOMContentLoaded", () => {
  const aiText = "AI-Powered ";
  const mainText = "UPI Fraud Detection System";

  const aiSpan = document.getElementById("type-ai");
  const mainSpan = document.getElementById("type-main");

  let aiIndex = 0;
  let mainIndex = 0;
  let phase = "ai";

  function typeWriter() {
    if (phase === "ai") {
      if (aiIndex < aiText.length) {
        aiSpan.textContent += aiText.charAt(aiIndex);
        aiIndex++;
        setTimeout(typeWriter, 120);
      } else {
        phase = "main";
        setTimeout(typeWriter, 300);
      }
    } 
    else if (phase === "main") {
      if (mainIndex < mainText.length) {
        mainSpan.textContent += mainText.charAt(mainIndex);
        mainIndex++;
        setTimeout(typeWriter, 120);
      } else {
        // ⏳ stay for 1 minute, then restart
        setTimeout(() => {
          aiSpan.textContent = "";
          mainSpan.textContent = "";
          aiIndex = 0;
          mainIndex = 0;
          phase = "ai";
          typeWriter();
        }, 60000);
      }
    }
  }

  typeWriter();
});


