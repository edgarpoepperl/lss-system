from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from database.models import Lead

router = APIRouter()


@router.put("/leads/{lead_id}/status")
def update_lead_status(lead_id: int, status: str, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    lead.status = status
    db.commit()
    db.refresh(lead)

    return {"success": True, "status": lead.status}

// =========================================================
// LOAD LEADS
// =========================================================

export async function loadLeads() {
  console.log("🚀 LOAD LEADS START");

  try {
    const res = await fetch("/leads");

    if (!res.ok) {
      throw new Error("API Fehler: " + res.status);
    }

    const leads = await res.json();

    console.log("✅ LEADS:", leads);

    renderLeads(leads);

  } catch (err) {
    console.error("❌ FEHLER:", err);
  }
}


// =========================================================
// RENDER LEADS
// =========================================================

function renderLeads(leads) {
  console.log("🎨 RENDER START");
  row.style.background = "red";
  const container = document.getElementById("leadTableBody");

  if (!container) {
    console.error("❌ Container nicht gefunden");
    return;
  }

  container.innerHTML = "";

  if (!leads || leads.length === 0) {
    container.innerHTML = "<div>Keine Leads vorhanden</div>";
    return;
  }

  leads.forEach((lead) => {
    const row = document.createElement("div");
    row.className = "lead-row";

    row.innerHTML = `
      <div>•</div>
      <div>${lead.name || "-"}</div>
      <div>${truncate(lead.message)}</div>
      <div>${lead.email || "-"}</div>
      <div>-</div>
    `;

    // 🔥 CLICK FIX
    row.onclick = (e) => {
      console.log("🔥 CLICK FIXED", lead);

      e.stopPropagation(); // verhindert Blockaden

      openModal(lead);
    };

    container.appendChild(row);
  });

  console.log("✅ RENDER DONE");
}


// =========================================================
// MODAL
// =========================================================

function openModal(lead) {
  document.getElementById("modalName").textContent = lead.name || "-";
  document.getElementById("modalEmail").textContent = lead.email || "-";
  document.getElementById("modalPhone").textContent = lead.phone || "-";
  document.getElementById("modalMessage").textContent = lead.message || "-";

  document.getElementById("leadModal").classList.remove("hidden");
}

function closeModal() {
  document.getElementById("leadModal").classList.add("hidden");
}


// =========================================================
// INIT
// =========================================================

document.addEventListener("DOMContentLoaded", () => {
  console.log("DOM READY");

  loadLeads();

  const btn = document.getElementById("closeModal");

  if (btn) {
    btn.addEventListener("click", closeModal);
  }
});


// =========================================================
// HELPER
// =========================================================

function truncate(text, max = 80) {
  if (!text) return "-";
  return text.length > max ? text.substring(0, max) + "..." : text;
}