import { getLeadId } from "./state.js";

export async function loadTrace(){

    const leadId = getLeadId();
    if(!leadId) return;

    const res = await fetch(`/debug/lead/${leadId}`);
    if(!res.ok) return;

    const data = await res.json();

    const box = document.getElementById("traceContent");

    if(!box) return;

    let html = "";

    // Lead Info
    html += `
        <div class="trace-lead">
            <b>Lead:</b> ${data.lead.id}<br>
            <b>Name:</b> ${data.lead.name || "-"}<br>
            <b>Anfrage:</b> ${data.lead.message || "-"}
        </div>
    `;

    data.trace.forEach(step => {

        const s = step.step;
        const d = step.data || {};

        if(s === "analysis"){

            html += `
            <div class="trace-block">
                <div class="trace-title">Analyse</div>
                Projekt: ${d.project || "-"}<br>
                Subtype: ${d.subtype || "-"}<br>
                Bedarf: ${(d.needs || []).join(", ") || "-"}<br>
                Score: ${d.score || "-"}
            </div>
            `;
        }

        if(s === "decision_items"){

            html += `
            <div class="trace-block">
                <div class="trace-title">Decision Engine</div>
                ${(d.items || []).join("<br>")}
            </div>
            `;
        }

        if(s === "offer_generated"){

            html += `
            <div class="trace-block">
                <div class="trace-title">Angebot</div>
                Preis: ${d.total || 0} €
            </div>
            `;
        }

    });

    box.innerHTML = html;

}