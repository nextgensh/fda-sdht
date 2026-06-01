"""Build index.html for the FDA sDHT list GitHub Pages site."""

with open('/tmp/table_rows.html') as f:
    table_rows_html = f.read()

html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>FDA sDHT Cleared Device List 2014&#x2013;2025</title>
  <meta name="description" content="Complete archival list of FDA-cleared sensor-based digital health technologies (sDHTs) from 2014 to 2025, including wearables, CGMs, biosensors, and remote patient monitoring devices.">
  <style>
    *, *::before, *::after { box-sizing: border-box; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: #f6f8fa;
      color: #24292f;
      margin: 0;
      padding: 0;
    }

    header {
      background: #0d1117;
      color: #e6edf3;
      padding: 24px 32px;
      border-bottom: 1px solid #30363d;
    }

    header h1 {
      margin: 0 0 8px 0;
      font-size: 1.5rem;
      font-weight: 600;
    }

    header p {
      margin: 0;
      font-size: 0.875rem;
      color: #8b949e;
    }

    header a { color: #58a6ff; text-decoration: none; }
    header a:hover { text-decoration: underline; }

    .badge {
      display: inline-block;
      background: #238636;
      color: #fff;
      font-size: 0.75rem;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 12px;
      margin-left: 10px;
      vertical-align: middle;
    }

    .notice {
      background: #ddf4ff;
      border: 1px solid #54aeff;
      border-radius: 6px;
      padding: 12px 20px;
      margin: 20px 32px;
      font-size: 0.875rem;
      color: #0550ae;
    }

    .container { padding: 0 32px 40px; }

    .controls {
      display: flex;
      gap: 12px;
      align-items: center;
      margin: 16px 0;
      flex-wrap: wrap;
    }

    .controls input {
      padding: 6px 12px;
      border: 1px solid #d0d7de;
      border-radius: 6px;
      font-size: 0.875rem;
      width: 300px;
      background: #fff;
    }

    .controls input:focus {
      outline: none;
      border-color: #0969da;
      box-shadow: 0 0 0 3px rgba(9,105,218,0.15);
    }

    .controls select {
      padding: 6px 12px;
      border: 1px solid #d0d7de;
      border-radius: 6px;
      font-size: 0.875rem;
      background: #fff;
    }

    .count {
      font-size: 0.875rem;
      color: #57606a;
      margin-left: auto;
    }

    .table-wrapper {
      overflow-x: auto;
      border: 1px solid #d0d7de;
      border-radius: 6px;
      background: #fff;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.875rem;
    }

    thead th {
      background: #f6f8fa;
      padding: 10px 14px;
      text-align: left;
      font-weight: 600;
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: #57606a;
      border-bottom: 1px solid #d0d7de;
      cursor: pointer;
      white-space: nowrap;
      user-select: none;
    }

    thead th:hover { background: #eef1f4; }
    thead th.sort-asc::after { content: " \u2191"; }
    thead th.sort-desc::after { content: " \u2193"; }

    tbody tr.odd  { background: #fff; }
    tbody tr.even { background: #f6f8fa; }
    tbody tr:hover { background: #eef6ff; }

    td {
      padding: 9px 14px;
      border-bottom: 1px solid #eaecef;
      vertical-align: top;
    }

    td:first-child {
      white-space: nowrap;
      font-variant-numeric: tabular-nums;
      color: #57606a;
      font-size: 0.82rem;
    }

    td a {
      color: #0969da;
      text-decoration: none;
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 0.8rem;
    }

    td a:hover { text-decoration: underline; }

    .panel-tag {
      display: inline-block;
      padding: 2px 7px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 500;
      white-space: nowrap;
    }

    .panel-cardiovascular   { background: #ffeef0; color: #cf222e; }
    .panel-clinical         { background: #fff8c5; color: #7d4e00; }
    .panel-neurology        { background: #ddf4ff; color: #0550ae; }
    .panel-anesthesiology   { background: #dafbe1; color: #1a7f37; }
    .panel-radiology        { background: #f1f0ff; color: #5436da; }
    .panel-ophthalmic       { background: #fff1e5; color: #953800; }
    .panel-general          { background: #eafaf1; color: #1f6b3a; }
    .panel-default          { background: #f6f8fa; color: #57606a; }

    .product-code {
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 0.8rem;
      color: #57606a;
    }

    tr.hidden { display: none; }

    footer {
      text-align: center;
      padding: 24px;
      font-size: 0.8rem;
      color: #57606a;
      border-top: 1px solid #d0d7de;
      background: #f6f8fa;
    }

    footer a { color: #0969da; text-decoration: none; }
    footer a:hover { text-decoration: underline; }
  </style>
</head>
<body>

<header>
  <h1>
    FDA Sensor-Based Digital Health Technologies (sDHT)
    <span class="badge">215 Devices</span>
  </h1>
  <p>
    FDA-cleared sDHTs between 2014 and 2025 &mdash; sourced from
    <a href="https://medtechspectrum.com/news/38/24543/fda-lists-200-sensor-based-digital-health-devices-cleared-between-20142025-redefining-remote-patient-monitoring.html"
       target="_blank" rel="noopener">MedTech Spectrum (July 14, 2025)</a>.
    Submission links go to the FDA 510(k) database.
    This page is an archival snapshot preserved in case the original article changes.
  </p>
</header>

<div class="notice">
  <strong>Archival snapshot</strong> captured May 31, 2026 from
  <a href="https://medtechspectrum.com/news/38/24543/fda-lists-200-sensor-based-digital-health-devices-cleared-between-20142025-redefining-remote-patient-monitoring.html"
     target="_blank" rel="noopener">MedTech Spectrum</a>.
  For the authoritative and most current data, visit the
  <a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm" target="_blank" rel="noopener">FDA 510(k) Premarket Notification database</a>.
</div>

<div class="container">
  <div class="controls">
    <input type="text" id="searchInput" placeholder="Search devices, companies, product codes&hellip;" oninput="filterTable()">
    <select id="panelFilter" onchange="filterTable()">
      <option value="">All Panels</option>
      <option value="Cardiovascular">Cardiovascular</option>
      <option value="Clinical Chemistry">Clinical Chemistry</option>
      <option value="Neurology">Neurology</option>
      <option value="Anesthesiology">Anesthesiology</option>
      <option value="Radiology">Radiology</option>
      <option value="Ophthalmic">Ophthalmic</option>
      <option value="General">General &amp; Plastic Surgery</option>
    </select>
    <span class="count" id="rowCount">Showing 215 of 215 devices</span>
  </div>

  <div class="table-wrapper">
    <table id="deviceTable">
      <thead>
        <tr>
          <th onclick="sortTable(0)">Date of Final Decision</th>
          <th onclick="sortTable(1)">Submission No.</th>
          <th onclick="sortTable(2)">Device</th>
          <th onclick="sortTable(3)">Company</th>
          <th onclick="sortTable(4)">Panel (Lead)</th>
          <th onclick="sortTable(5)">Product Code</th>
        </tr>
      </thead>
      <tbody id="tableBody">
""" + table_rows_html + """      </tbody>
    </table>
  </div>
</div>

<footer>
  <p>
    Data sourced from
    <a href="https://medtechspectrum.com/news/38/24543/fda-lists-200-sensor-based-digital-health-devices-cleared-between-20142025-redefining-remote-patient-monitoring.html"
       target="_blank" rel="noopener">MedTech Spectrum &mdash; FDA Lists 200+ sDHTs Cleared 2014&ndash;2025</a>
    &bull;
    Archival snapshot: May 31, 2026
    &bull;
    Authoritative source:
    <a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm" target="_blank" rel="noopener">FDA 510(k) Database</a>
  </p>
</footer>

<script>
  const allRows = Array.from(document.querySelectorAll('#tableBody tr'));
  const totalCount = allRows.length;

  function getPanelClass(panel) {
    const p = panel.toLowerCase();
    if (p.includes('cardiovascular'))  return 'panel-cardiovascular';
    if (p.includes('clinical'))        return 'panel-clinical';
    if (p.includes('neurology'))       return 'panel-neurology';
    if (p.includes('anesthesiology'))  return 'panel-anesthesiology';
    if (p.includes('radiology'))       return 'panel-radiology';
    if (p.includes('ophthalmic'))      return 'panel-ophthalmic';
    if (p.includes('general') || p.includes('plastic')) return 'panel-general';
    return 'panel-default';
  }

  // Decorate panel and product code cells
  allRows.forEach(row => {
    const panelCell = row.cells[4];
    if (panelCell) {
      const text = panelCell.textContent.trim();
      panelCell.innerHTML = '<span class="panel-tag ' + getPanelClass(text) + '">' + text + '</span>';
    }
    const codeCell = row.cells[5];
    if (codeCell) codeCell.classList.add('product-code');
  });

  function filterTable() {
    const query = document.getElementById('searchInput').value.toLowerCase();
    const panel = document.getElementById('panelFilter').value.toLowerCase();
    let visible = 0;

    allRows.forEach(row => {
      const text = row.textContent.toLowerCase();
      const rowPanel = row.cells[4] ? row.cells[4].textContent.toLowerCase() : '';
      const show = (!query || text.includes(query)) && (!panel || rowPanel.includes(panel));
      row.classList.toggle('hidden', !show);
      if (show) {
        row.classList.remove('odd', 'even');
        row.classList.add(visible % 2 === 0 ? 'odd' : 'even');
        visible++;
      }
    });

    document.getElementById('rowCount').textContent =
      'Showing ' + visible + ' of ' + totalCount + ' devices';
  }

  let sortCol = 0;
  let sortAsc = false;

  function sortTable(col) {
    const headers = document.querySelectorAll('thead th');
    headers.forEach(h => h.classList.remove('sort-asc', 'sort-desc'));

    if (sortCol === col) {
      sortAsc = !sortAsc;
    } else {
      sortCol = col;
      sortAsc = true;
    }

    headers[col].classList.add(sortAsc ? 'sort-asc' : 'sort-desc');

    const tbody = document.getElementById('tableBody');
    const visibleRows = Array.from(tbody.querySelectorAll('tr:not(.hidden)'));

    visibleRows.sort((a, b) => {
      const aText = a.cells[col] ? a.cells[col].textContent.trim() : '';
      const bText = b.cells[col] ? b.cells[col].textContent.trim() : '';

      if (col === 0) {
        const parse = s => { const [m,d,y] = s.split('/'); return new Date(y, m-1, d); };
        return sortAsc ? parse(aText) - parse(bText) : parse(bText) - parse(aText);
      }
      return sortAsc ? aText.localeCompare(bText) : bText.localeCompare(aText);
    });

    visibleRows.forEach(r => tbody.appendChild(r));
  }
</script>

</body>
</html>"""

with open('/home/shravan/Projects/fda-sdht-list/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html written successfully.")
