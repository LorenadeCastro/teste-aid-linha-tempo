document.addEventListener("DOMContentLoaded", () => {

fetch('/data.json')
  .then(res => res.json())
  .then(projetos => {

    const container = document.getElementById('dashboard');

    projetos.forEach(p => {

      const indicadores = (p.indicadores || [])
        .map(i => `<div>${i}</div>`).join("");

      const ganhos = (p.ganhos || [])
        .map(g => `<li>${g}</li>`).join("");

      // 🎯 STATUS VISUAL (ESSENCIAL)
      const statusClass =
        p.status === "ok" ? "ok" :
        p.status === "warning" ? "warning" : "danger";

      // 📅 TIMELINE (se existir)
      const timeline = (p.timeline || [])
        .map(t => `<div class="timeline-item">📅 ${t.data} - ${t.evento}</div>`)
        .join("");

      const div = document.createElement('div');
      div.className = `card ${statusClass}`;

      div.innerHTML = `
        <div class="header">
          <h2>${p.nome}</h2>
          <span>${p.status}</span>
        </div>

        <p>${p.resumo || ''}</p>

        <div class="kpi">
          <div>📊 ${p.progresso}%</div>
          <div>🐞 ${p.issues_abertas}</div>
          <div>✅ ${p.issues_fechadas}</div>
        </div>

        <div class="kpi">
          ${indicadores}
        </div>

        <h4>Ganhos</h4>
        <ul>${ganhos}</ul>

        ${timeline ? `
          <h4>Timeline</h4>
          <div class="timeline">${timeline}</div>
        ` : ""}

        <p>
          🔗 <a href="${p.issues}" target="_blank">Issues</a> |
          📊 <a href="${p.board}" target="_blank">Board</a> |
          📄 <a href="${p.atas}" target="_blank">Atas</a>
        </p>

        <p>
          👉 <a href="${p.detalhe_url || '#'}">Ver detalhes</a>
        </p>
      `;

      container.appendChild(div);
    });
  });
});
