
// Date & time field
function addPrintTimestamp() {
    const container = document.getElementById("print-timestamp-container");
    if (!container) return;

    container.innerHTML = ""; // Clear any previous timestamp

    const now = new Date();
    const options = { year: 'numeric', month: 'short', day: '2-digit', 
                      hour: '2-digit', minute: '2-digit', second: '2-digit' };
    const formatted = now.toLocaleString('en-GB', options);

    const span = document.createElement("span");
    span.textContent = `Printed on: ${formatted}`;
    span.style.fontWeight = "bold";
    span.style.float = "right";
    container.appendChild(span);
}

// Run after page loads
window.addEventListener("load", addPrintTimestamp);


// Calculation
function calculateTotals() {
    const usd = parseFloat(document.getElementById("id_total_usd_received").value) || 0;
    const rate = parseFloat(document.getElementById("id_conversion_rate").value) || 0;
    const total_ksh = usd * rate;
    document.getElementById("total_ksh_display").value = total_ksh.toFixed(2);

    const pastor = parseFloat(document.getElementById("id_pastor_token").value) || 0;
    const conf = parseFloat(document.getElementById("id_conference").value) || 0;
    const sem = parseFloat(document.getElementById("id_seminar").value) || 0;
    const misc = parseFloat(document.getElementById("id_miscellaneous").value) || 0;

    const total_expenditure = pastor + conf + sem + misc;
    document.getElementById("total_expenditure_display").value = total_expenditure.toFixed(2);

    // Update hidden input so form saves correctly
    document.getElementById("id_total_expenditure").value = total_expenditure.toFixed(2);

    // Update balance carried forward dynamically (optional)
    const tithe = parseFloat(document.getElementById("id_total_tithe_received").value) || 0;
    const balance = total_ksh + tithe - total_expenditure;
    document.getElementById("balance_display")?.setAttribute("value", balance.toFixed(2));
}

// Event listeners
["total_usd_received", "conversion_rate", "pastor_token", "conference", "seminar", "miscellaneous", "total_tithe_received"]
.forEach(id => {
    const el = document.getElementById("id_" + id);
    if(el) el.addEventListener("input", calculateTotals);
});

// Initialize totals on page load
calculateTotals();



