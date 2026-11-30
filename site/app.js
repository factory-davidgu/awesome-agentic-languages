import {
  ACTIVITY_BANDS,
  MIN_CITATIONS_OPTIONS,
  MIN_STARS_OPTIONS,
  PAPER_YEARS,
  PROJECT_PRESETS,
  PROJECT_STATUSES,
  PROJECT_YEARS,
  computeAnalyticsData,
  createDefaultPaperState,
  createDefaultProjectState,
  createDefaultState,
  escapeHtml,
  filterPapers,
  filterProjects,
  formatCompactNumber,
  formatDateShort,
  formatDelta,
  formatNumber,
  formatPercent,
  formatRate,
  formatRelativeDays,
  getActivityMeta,
  getArxivCategories,
  getTagCounts,
  getTopLicenses,
  paginate,
  papersToCsv,
  parseQueryToState,
  projectsToCsv,
  serializeStateToQuery,
  sortPapers,
  sortProjects,
  toJsonExport,
} from './data-logic.js';

import {
  renderActivityDistribution,
  renderCategoryStackedBar,
  renderHorizontalRankingChart,
  renderStarSparkline,
  renderYearTimelineBar,
} from './charts.js';

/* -------------------------------------------------------------------------- */
/* Application State                                                          */
/* -------------------------------------------------------------------------- */

const DEFAULT_VISIBLE_COLS = {
  category: true,
  year: true,
  stars: true,
  forks: true,
  fork_star_ratio: false,
  activity: true,
  hn: true,
  papers: true,
  citations: true,
  license: true,
  tags: true,
};

const TOGGLEABLE_PROJECT_COLS = [
  { key: 'forks', label: 'Forks' },
  { key: 'fork_star_ratio', label: 'Fork / Star %' },
  { key: 'hn', label: 'HN' },
  { key: 'papers', label: 'Papers' },
  { key: 'citations', label: 'Citations' },
  { key: 'license', label: 'License' },
  { key: 'tags', label: 'Tags' },
];

const PROJECT_TABLE_COLUMNS = [
  { key: 'name', label: 'Project', sortable: true, defaultDir: 'asc', alwaysVisible: true },
  { key: 'category', label: 'Category', sortable: true, defaultDir: 'asc', alwaysVisible: true },
  { key: 'year', label: 'Year', sortable: true, defaultDir: 'desc', numeric: true, alwaysVisible: true },
  { key: 'stars', label: 'Stars', sortable: true, defaultDir: 'desc', numeric: true, alwaysVisible: true },
  { key: 'forks', label: 'Forks', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'fork_star_ratio', label: 'Fork %', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'activity', label: 'Last Activity', sortable: true, defaultDir: 'desc', alwaysVisible: true },
  { key: 'hn', label: 'HN', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'papers', label: 'Papers', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'citations', label: 'Citations', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'license', label: 'License', sortable: true, defaultDir: 'asc' },
  { key: 'tags', label: 'Tags', sortable: false },
];

const PAPER_TABLE_COLUMNS = [
  { key: 'title', label: 'Title & Venue', sortable: true, defaultDir: 'asc' },
  { key: 'date', label: 'Date / Year', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'citations', label: 'Citations', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'citations_per_year', label: 'Cites / yr', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'hn', label: 'HN', sortable: true, defaultDir: 'desc', numeric: true },
  { key: 'theme', label: 'Theme', sortable: true, defaultDir: 'asc' },
  { key: 'projects', label: 'Projects', sortable: true, defaultDir: 'desc' },
  { key: 'tags', label: 'Tags', sortable: false },
];

let DATA = null;
let projectById = new Map();
let paperById = new Map();
let categoryById = new Map();
let classificationById = new Map();
let themeById = new Map();
let allProjectTags = [];
let allPaperTags = [];

let state = createDefaultState();
let visibleCols = loadVisibleCols();
let density = loadDensity();

let currentFilteredProjects = [];
let currentFilteredPapers = [];

/* -------------------------------------------------------------------------- */
/* LocalStorage Persistence                                                   */
/* -------------------------------------------------------------------------- */

function loadVisibleCols() {
  try {
    const raw = localStorage.getItem('aal-project-cols');
    if (raw) return { ...DEFAULT_VISIBLE_COLS, ...JSON.parse(raw) };
  } catch (_) {}
  return { ...DEFAULT_VISIBLE_COLS };
}

function saveVisibleCols() {
  try {
    localStorage.setItem('aal-project-cols', JSON.stringify(visibleCols));
  } catch (_) {}
}

function loadDensity() {
  try {
    const d = localStorage.getItem('aal-density');
    if (d === 'compact' || d === 'comfortable') return d;
  } catch (_) {}
  return 'comfortable';
}

function saveDensity() {
  try {
    localStorage.setItem('aal-density', density);
  } catch (_) {}
}

function toggleTheme() {
  const current = document.documentElement.getAttribute('data-theme') || 'light';
  const next = current === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', next);
  try {
    localStorage.setItem('aal-theme', next);
  } catch (_) {}
}

/* -------------------------------------------------------------------------- */
/* DOM Helpers & URL Sync                                                     */
/* -------------------------------------------------------------------------- */

const $ = (id) => document.getElementById(id);

function syncUrl() {
  try {
    const query = serializeStateToQuery(state);
    const nextUrl = query ? `${window.location.pathname}?${query}` : window.location.pathname;
    window.history.replaceState(null, '', nextUrl);
  } catch (_) {}
}

function downloadFile(content, filename, mimeType) {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function closeAllPopovers() {
  ['proj-cols-menu', 'proj-tags-menu', 'paper-tags-menu'].forEach((id) => {
    const el = $(id);
    if (el) el.classList.add('hidden');
  });
  ['proj-cols-btn', 'proj-tags-btn', 'paper-tags-btn'].forEach((id) => {
    const btn = $(id);
    if (btn) btn.setAttribute('aria-expanded', 'false');
  });
}

function externalLinkSvg() {
  return `<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>`;
}

/* -------------------------------------------------------------------------- */
/* Initialization & Data Load                                                 */
/* -------------------------------------------------------------------------- */

async function init() {
  bindStaticEvents();
  applyDensityUI();

  try {
    const res = await fetch('./data/explorer.json', { cache: 'no-cache' });
    if (!res.ok) {
      throw new Error(`HTTP ${res.status} loading ./data/explorer.json`);
    }
    DATA = await res.json();
    hydrateIndexes(DATA);
    state = parseQueryToState(window.location.search);
    populateStaticControls();
    renderHeaderAndKpis();
    renderAll();
    if (state.drawer) {
      openDrawer(state.drawer.type, state.drawer.id, { skipSync: true });
    }
  } catch (err) {
    showErrorBanner(err);
  }
}

function showErrorBanner(err) {
  const banner = $('status-banner');
  banner.classList.remove('hidden');
  banner.classList.add('error');
  banner.innerHTML = `<strong>Unable to load explorer dataset (<code>./data/explorer.json</code>).</strong> ${escapeHtml(
    err && err.message ? err.message : String(err)
  )}. If opening locally, serve the <code>site/</code> directory via <code>python3 -m http.server</code>.`;
}

function hydrateIndexes(data) {
  const projects = Array.isArray(data.projects) ? data.projects : [];
  const papers = Array.isArray(data.papers) ? data.papers : [];
  const tax = data.taxonomy || {};

  projectById = new Map(projects.map((p) => [p.id, p]));
  paperById = new Map(papers.map((w) => [w.id, w]));
  categoryById = new Map((tax.categories || []).map((c) => [c.id, c]));
  classificationById = new Map((tax.classifications || []).map((c) => [c.id, c]));
  themeById = new Map((tax.themes || []).map((t) => [t.id, t]));
  allProjectTags = getTagCounts(projects);
  allPaperTags = getTagCounts(papers);
}

/* -------------------------------------------------------------------------- */
/* Header, KPIs & Static Control Population                                   */
/* -------------------------------------------------------------------------- */

function renderHeaderAndKpis() {
  const repoUrl = (DATA.repo_url || 'https://github.com/factory-davidgu/awesome-agentic-languages').replace(/\/+$/, '');
  $('link-repo').href = repoUrl;
  $('link-design').href = `${repoUrl}/blob/main/docs/design-ideas.md`;
  $('link-matrix').href = `${repoUrl}/blob/main/docs/comparison-matrix.md`;
  $('link-taxonomy').href = `${repoUrl}/blob/main/docs/taxonomy.md`;

  const projects = DATA.projects || [];
  const papers = DATA.papers || [];
  const stats = DATA.stats || {};

  const totalProjects = stats.total_projects ?? projects.length;
  const featuredProjects = stats.featured_projects ?? projects.filter((p) => p.tier === 'featured').length;
  const watchlistProjects = stats.watchlist_projects ?? projects.filter((p) => p.tier === 'watchlist').length;
  const totalStars = stats.total_stars ?? projects.reduce((s, p) => s + (p.stars || 0), 0);
  const active30d = stats.active_30d_projects ?? projects.filter((p) => p.activity_band === 'active-30d').length;
  const active90d = stats.active_90d_projects ?? projects.filter((p) => p.activity_band === 'active-30d' || p.activity_band === 'active-90d').length;
  const totalWorks = stats.total_works ?? papers.length;
  const totalPapers = stats.total_papers ?? papers.filter((w) => w.kind === 'paper').length;
  const totalEssays = stats.total_essays ?? papers.filter((w) => w.kind === 'essay').length;
  const totalCitations = stats.total_citations ?? papers.reduce((s, w) => s + (w.citations || 0), 0);
  const papersWithCitations = stats.papers_with_citations ?? papers.filter((w) => w.citations != null && w.citations > 0).length;
  const hnProjects = stats.hn_matched_projects ?? projects.filter((p) => (p.hn_story_count || 0) > 0).length;
  const hnWorks = stats.hn_matched_works ?? papers.filter((w) => (w.hn_story_count || 0) > 0).length;

  const kpis = [
    {
      label: 'Tracked Projects',
      value: formatNumber(totalProjects),
      sub: `${formatNumber(featuredProjects)} featured · ${formatNumber(watchlistProjects)} watchlist`,
    },
    {
      label: 'Combined Stars',
      value: formatCompactNumber(totalStars),
      title: `${formatNumber(totalStars)} total GitHub stars`,
      sub: `Across tracked GitHub repos`,
    },
    {
      label: 'Active (30d)',
      value: formatNumber(active30d),
      sub: `${formatNumber(active90d)} active within 90d`,
    },
    {
      label: 'Papers & Essays',
      value: formatNumber(totalWorks),
      sub: `${formatNumber(totalPapers)} papers · ${formatNumber(totalEssays)} essays`,
    },
    {
      label: 'Total Citations',
      value: totalCitations > 0 ? formatCompactNumber(totalCitations) : '-',
      title: totalCitations > 0 ? `${formatNumber(totalCitations)} total citations` : 'No citation data yet',
      sub:
        papersWithCitations > 0
          ? `Across ${formatNumber(papersWithCitations)} cited works`
          : 'Citation metrics pending',
    },
    {
      label: 'HN Discussions',
      value: formatNumber(hnProjects + hnWorks),
      sub: `${formatNumber(hnProjects)} projects · ${formatNumber(hnWorks)} works`,
    },
  ];

  $('kpi-grid').innerHTML = kpis
    .map(
      (k) => `<div class="kpi-card"${k.title ? ` title="${escapeHtml(k.title)}"` : ''}>
        <div class="kpi-label">${escapeHtml(k.label)}</div>
        <div class="kpi-value">${escapeHtml(k.value)}</div>
        <div class="kpi-sub">${escapeHtml(k.sub)}</div>
      </div>`
    )
    .join('');

  const updated = formatDateShort(DATA.generated_at);
  const snapshots = Array.isArray(stats.snapshot_dates) ? stats.snapshot_dates.length : 0;
  $('meta-updated').textContent = `Last updated ${updated}${snapshots > 0 ? ` · ${snapshots} GitHub ${snapshots === 1 ? 'snapshot' : 'snapshots'}` : ''}`;
  $('footer-stats').textContent = `${formatNumber(totalProjects)} projects · ${formatNumber(totalWorks)} works · updated ${updated}`;

  $('tab-count-projects').textContent = formatNumber(totalProjects);
  $('tab-count-papers').textContent = formatNumber(totalWorks);

  // Segmented counts
  const setSegCount = (attr, val, count) => {
    const el = document.querySelector(`[data-${attr}="${val}"]`);
    if (el) el.textContent = formatNumber(count);
  };
  setSegCount('tier-count', 'all', totalProjects);
  setSegCount('tier-count', 'featured', featuredProjects);
  setSegCount('tier-count', 'watchlist', watchlistProjects);

  const arxivCount = stats.arxiv_papers ?? papers.filter((w) => Boolean(w.arxiv_id)).length;
  setSegCount('kind-count', 'all', totalWorks);
  setSegCount('kind-count', 'paper', totalPapers);
  setSegCount('kind-count', 'essay', totalEssays);
  setSegCount('kind-count', 'arxiv', arxivCount);
}

function populateStaticControls() {
  const tax = DATA.taxonomy || {};
  const projects = DATA.projects || [];
  const papers = DATA.papers || [];

  // Project presets
  $('proj-presets').innerHTML = PROJECT_PRESETS.map(
    (p) => `<button type="button" class="preset-chip" data-preset="${escapeHtml(p.id)}" aria-pressed="false">${escapeHtml(p.label)}</button>`
  ).join('');

  // Project Category grouped select
  const categories = tax.categories || [];
  const groups = [
    { id: 'core', label: 'Core Agentic PLs & DSLs' },
    { id: 'ecosystem', label: 'Ecosystems & Inspirations' },
    { id: 'secondary', label: 'Secondary & Classical Lineage' },
  ];
  const catOptions = [`<option value="">All Categories</option>`];
  for (const g of groups) {
    const items = categories.filter((c) => c.group === g.id);
    if (items.length === 0) continue;
    catOptions.push(
      `<optgroup label="${escapeHtml(g.label)}">${items
        .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.label)}</option>`)
        .join('')}</optgroup>`
    );
  }
  $('proj-cat').innerHTML = catOptions.join('');

  // Classification
  const classifications = tax.classifications || [];
  $('proj-cls').innerHTML = [
    `<option value="">All Classifications</option>`,
    ...classifications.map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.label)}</option>`),
  ].join('');

  // Activity
  $('proj-act').innerHTML = [
    `<option value="">Any Activity</option>`,
    ...ACTIVITY_BANDS.map((b) => `<option value="${escapeHtml(b.id)}">${escapeHtml(b.label)}</option>`),
  ].join('');

  // Status
  $('proj-status').innerHTML = [
    `<option value="">All Statuses</option>`,
    ...PROJECT_STATUSES.map((s) => `<option value="${escapeHtml(s.id)}">${escapeHtml(s.label)}</option>`),
  ].join('');

  // Project Year
  $('proj-year').innerHTML = [
    `<option value="">All Years</option>`,
    ...PROJECT_YEARS.map((y) => `<option value="${escapeHtml(y.id)}">${escapeHtml(y.label)}</option>`),
  ].join('');

  // Min Stars
  $('proj-stars').innerHTML = MIN_STARS_OPTIONS.map((v) =>
    v === 0
      ? `<option value="0">Any Stars</option>`
      : `<option value="${v}">${formatNumber(v)}+ Stars</option>`
  ).join('');

  // Licenses
  const licenses = getTopLicenses(projects, 16);
  $('proj-license').innerHTML = [
    `<option value="">All Licenses</option>`,
    ...licenses.map(
      (l) => `<option value="${escapeHtml(l.id)}">${escapeHtml(l.id)} (${l.count})</option>`
    ),
  ].join('');

  // Column chooser menu
  renderColumnChooser();

  // Paper Theme
  const themes = tax.themes || [];
  $('paper-theme').innerHTML = [
    `<option value="">All Themes</option>`,
    ...themes.map((t) => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.label)}</option>`),
  ].join('');

  // Paper Year
  $('paper-year').innerHTML = [
    `<option value="">All Years</option>`,
    ...PAPER_YEARS.map((y) => `<option value="${escapeHtml(y.id)}">${escapeHtml(y.label)}</option>`),
  ].join('');

  // Paper arXiv category
  const arxivCats = getArxivCategories(papers);
  $('paper-acat').innerHTML = [
    `<option value="">All arXiv Categories</option>`,
    ...arxivCats.map(
      (c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.id)} (${c.count})</option>`
    ),
  ].join('');

  // Min Citations
  $('paper-cites').innerHTML = MIN_CITATIONS_OPTIONS.map((v) =>
    v === 0
      ? `<option value="0">Any Citations</option>`
      : `<option value="${v}">${formatNumber(v)}+ Citations</option>`
  ).join('');
}

function renderColumnChooser() {
  $('proj-cols-menu').innerHTML = TOGGLEABLE_PROJECT_COLS.map(
    (c) => `<label class="popover-check">
      <span class="popover-check-left">
        <input type="checkbox" data-col-toggle="${escapeHtml(c.key)}" ${visibleCols[c.key] ? 'checked' : ''}>
        <span class="popover-check-label">${escapeHtml(c.label)}</span>
      </span>
    </label>`
  ).join('');
}

function renderTagPicker(listElId, allTags, selectedTags, filterText, dataAttr) {
  const q = (filterText || '').trim().toLowerCase();
  const selectedSet = new Set(selectedTags || []);
  const filtered = q ? allTags.filter((t) => t.id.toLowerCase().includes(q)) : allTags;
  const shown = filtered.slice(0, 80);

  if (shown.length === 0) {
    $(listElId).innerHTML = `<div style="padding:8px;color:var(--text-muted);font-size:12px;">No matching tags</div>`;
    return;
  }

  $(listElId).innerHTML = shown
    .map(
      (t) => `<label class="popover-check">
        <span class="popover-check-left">
          <input type="checkbox" data-${dataAttr}="${escapeHtml(t.id)}" ${selectedSet.has(t.id) ? 'checked' : ''}>
          <span class="popover-check-label">${escapeHtml(t.id)}</span>
        </span>
        <span class="seg-count">${t.count}</span>
      </label>`
    )
    .join('');
}

function applyDensityUI() {
  const isCompact = density === 'compact';
  $('proj-table').classList.toggle('density-compact', isCompact);
  $('paper-table').classList.toggle('density-compact', isCompact);
  $('proj-density-label').textContent = isCompact ? 'Compact' : 'Comfortable';
}

/* -------------------------------------------------------------------------- */
/* Master Render                                                              */
/* -------------------------------------------------------------------------- */

function renderAll() {
  if (!DATA) return;
  renderTabs();
  if (state.tab === 'projects') {
    renderProjectsTab();
  } else if (state.tab === 'papers') {
    renderPapersTab();
  } else if (state.tab === 'analytics') {
    renderAnalyticsTab();
  }
  syncUrl();
}

function renderTabs() {
  document.querySelectorAll('.tab-btn').forEach((btn) => {
    const active = btn.dataset.tab === state.tab;
    btn.classList.toggle('active', active);
    btn.setAttribute('aria-selected', String(active));
  });
  $('panel-projects').classList.toggle('hidden', state.tab !== 'projects');
  $('panel-papers').classList.toggle('hidden', state.tab !== 'papers');
  $('panel-analytics').classList.toggle('hidden', state.tab !== 'analytics');
}

/* -------------------------------------------------------------------------- */
/* Tab 1: Projects                                                            */
/* -------------------------------------------------------------------------- */

function syncProjectControlsUI() {
  const p = state.projects;
  document.querySelectorAll('#proj-tier-seg .seg-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.tier === p.tier);
  });

  if ($('proj-search').value !== p.q) $('proj-search').value = p.q;
  $('proj-search-clear').classList.toggle('hidden', !p.q);

  const presetSet = new Set(p.presets);
  document.querySelectorAll('#proj-presets .preset-chip').forEach((btn) => {
    const on = presetSet.has(btn.dataset.preset);
    btn.classList.toggle('active', on);
    btn.setAttribute('aria-pressed', String(on));
  });

  const syncSelect = (id, val) => {
    const el = $(id);
    if (el.value !== String(val)) el.value = String(val);
    el.classList.toggle('is-filtered', Boolean(val) && String(val) !== '0');
  };
  syncSelect('proj-cat', p.category);
  syncSelect('proj-cls', p.classification);
  syncSelect('proj-act', p.activity);
  syncSelect('proj-status', p.status);
  syncSelect('proj-year', p.year);
  syncSelect('proj-stars', p.minStars);
  syncSelect('proj-license', p.license);

  const tagBtn = $('proj-tags-btn');
  tagBtn.textContent = p.tags.length > 0 ? `${p.tags.length} tag${p.tags.length > 1 ? 's' : ''} selected` : 'All tags';
  tagBtn.classList.toggle('is-filtered', p.tags.length > 0);
}

function hasActiveProjectFilters() {
  const p = state.projects;
  return Boolean(
    p.tier !== 'all' ||
      p.q.trim() ||
      p.presets.length > 0 ||
      p.category ||
      p.classification ||
      p.activity ||
      p.status ||
      p.year ||
      p.minStars > 0 ||
      p.license ||
      p.tags.length > 0
  );
}

function renderProjectActivePills() {
  const p = state.projects;
  const pills = [];
  if (p.category) {
    const c = categoryById.get(p.category);
    pills.push({ label: `Category: ${c ? c.short : p.category}`, clear: 'category' });
  }
  if (p.classification) {
    const c = classificationById.get(p.classification);
    pills.push({ label: c ? c.label : p.classification, clear: 'classification' });
  }
  if (p.activity) {
    pills.push({ label: `Activity: ${getActivityMeta(p.activity).label}`, clear: 'activity' });
  }
  if (p.status) pills.push({ label: `Status: ${p.status}`, clear: 'status' });
  if (p.year) pills.push({ label: `Year: ${p.year}`, clear: 'year' });
  if (p.minStars > 0) pills.push({ label: `${formatNumber(p.minStars)}+ stars`, clear: 'minStars' });
  if (p.license) pills.push({ label: `License: ${p.license}`, clear: 'license' });
  for (const tag of p.tags) {
    pills.push({ label: `#${tag}`, clear: `tag:${tag}` });
  }

  $('proj-active-pills').innerHTML = pills
    .map(
      (pill) => `<span class="filter-pill">${escapeHtml(pill.label)} <button type="button" data-clear-proj-pill="${escapeHtml(pill.clear)}" aria-label="Remove filter ${escapeHtml(pill.label)}">&times;</button></span>`
    )
    .join('');

  $('proj-reset-btn').classList.toggle('hidden', !hasActiveProjectFilters());
}

function renderProjectsTab() {
  syncProjectControlsUI();

  const allProjects = DATA.projects || [];
  const filtered = filterProjects(allProjects, state.projects);
  const sorted = sortProjects(filtered, state.projects.sortBy, state.projects.sortDir);
  currentFilteredProjects = sorted;

  const pageData = paginate(sorted, state.projects.page, state.projects.pageSize);
  state.projects.page = pageData.page;

  $('proj-match-count').textContent = `Showing ${formatNumber(sorted.length)} of ${formatNumber(allProjects.length)} projects`;
  renderProjectActivePills();

  // Table Head
  const activeCols = PROJECT_TABLE_COLUMNS.filter((c) => c.alwaysVisible || visibleCols[c.key]);
  $('proj-thead').innerHTML = `<tr>${activeCols
    .map((c) => {
      const isSorted = state.projects.sortBy === c.key;
      const arrow = isSorted ? (state.projects.sortDir === 'asc' ? '▲' : '▼') : '↕';
      const ariaSort = isSorted ? (state.projects.sortDir === 'asc' ? 'ascending' : 'descending') : 'none';
      const classes = [
        c.sortable ? 'sortable' : '',
        isSorted ? 'sorted' : '',
        c.numeric ? 'num-col' : '',
      ]
        .filter(Boolean)
        .join(' ');
      return `<th class="${classes}" ${c.sortable ? `data-proj-sort="${c.key}" tabindex="0" aria-sort="${ariaSort}"` : ''}>${escapeHtml(c.label)}${c.sortable ? `<span class="sort-ind" aria-hidden="true">${arrow}</span>` : ''}</th>`;
    })
    .join('')}</tr>`;

  // Table Body
  if (pageData.items.length === 0) {
    $('proj-tbody').innerHTML = `<tr><td colspan="${activeCols.length}">
      <div class="empty-state">
        <h3>No matching projects</h3>
        <p>Try broadening your search query or clearing one of the active filters.</p>
        <button type="button" class="btn btn-primary btn-sm" data-action="reset-projects">Reset all filters</button>
      </div>
    </td></tr>`;
  } else {
    const selectedTagSet = new Set(state.projects.tags);
    const activeDrawerId = state.drawer?.type === 'project' ? state.drawer.id : null;

    $('proj-tbody').innerHTML = pageData.items
      .map((p) => {
        const isSelected = activeDrawerId === p.id;
        const cells = activeCols.map((c) => renderProjectCell(p, c.key, selectedTagSet)).join('');
        return `<tr data-open-project="${escapeHtml(p.id)}" class="${isSelected ? 'row-selected' : ''}">${cells}</tr>`;
      })
      .join('');
  }

  renderPagination($('proj-pagination'), pageData, 'proj');
}

function renderProjectCell(p, key, selectedTagSet) {
  switch (key) {
    case 'name': {
      const tierBadge =
        p.tier === 'featured'
          ? `<span class="badge badge-featured">Featured</span>`
          : `<span class="badge badge-watchlist">Watchlist</span>`;
      const statusBadge =
        p.archived || p.status === 'archived'
          ? `<span class="badge badge-archived">Archived</span>`
          : p.status === 'research'
            ? `<span class="badge badge-research">Research</span>`
            : '';
      const extLink = p.url
        ? `<a class="ext-icon" href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer" title="Open ${escapeHtml(p.repo || p.url)}" data-stop-row="1">${externalLinkSvg()}</a>`
        : '';
      return `<td class="cell-main">
        <div class="row-title-line">
          <span class="row-name">${escapeHtml(p.name)}</span>
          ${extLink}
          ${tierBadge}
          ${statusBadge}
        </div>
        ${p.summary ? `<div class="row-summary" title="${escapeHtml(p.summary)}">${escapeHtml(p.summary)}</div>` : ''}
      </td>`;
    }
    case 'category': {
      const cat = categoryById.get(p.category);
      const label = cat ? cat.short : p.category;
      const full = cat ? cat.label : p.category;
      return `<td><span class="cat-pill cat-${escapeHtml(p.category)}" title="${escapeHtml(full)}">${escapeHtml(label)}</span></td>`;
    }
    case 'year':
      return `<td class="num-col num">${p.year != null ? escapeHtml(String(p.year)) : '<span class="muted-dash">-</span>'}</td>`;
    case 'stars': {
      if (p.stars == null) return `<td class="num-col num"><span class="muted-dash">-</span></td>`;
      const delta = p.stars_delta_30d != null ? p.stars_delta_30d : p.stars_delta_7d;
      const deltaWindow = p.stars_delta_30d != null ? '30d' : '7d';
      const deltaStr = formatDelta(delta);
      const deltaHtml = deltaStr
        ? `<span class="delta-pill ${delta > 0 ? 'delta-pos' : 'delta-neg'}" title="${escapeHtml(deltaStr)} stars (${deltaWindow})">${escapeHtml(deltaStr)}</span>`
        : '';
      return `<td class="num-col num" title="${escapeHtml(formatNumber(p.stars))} stars">${escapeHtml(formatCompactNumber(p.stars))}${deltaHtml}</td>`;
    }
    case 'forks':
      return p.forks != null
        ? `<td class="num-col num" title="${escapeHtml(formatNumber(p.forks))} forks">${escapeHtml(formatCompactNumber(p.forks))}</td>`
        : `<td class="num-col num"><span class="muted-dash">-</span></td>`;
    case 'fork_star_ratio':
      return p.fork_star_ratio != null
        ? `<td class="num-col num">${escapeHtml(formatPercent(p.fork_star_ratio))}</td>`
        : `<td class="num-col num"><span class="muted-dash">-</span></td>`;
    case 'activity': {
      const band = p.activity_band || 'no-repo';
      const meta = getActivityMeta(band);
      const pushDate = formatDateShort(p.pushed_at);
      const label =
        band === 'archived'
          ? 'Archived'
          : band === 'no-repo'
            ? 'No repo'
            : formatRelativeDays(p.days_since_push);
      const tip = p.pushed_at ? `Last push: ${pushDate} (${meta.label})` : meta.label;
      return `<td title="${escapeHtml(tip)}"><span class="activity-cell"><span class="activity-dot dot-${escapeHtml(band)}"></span><span class="num">${escapeHtml(label)}</span></span></td>`;
    }
    case 'hn': {
      if (!p.hn_story_count || p.hn_max_points == null) {
        return `<td class="num-col num"><span class="muted-dash">-</span></td>`;
      }
      const text = `${formatCompactNumber(p.hn_max_points)} pts${p.hn_total_comments ? ` · ${formatCompactNumber(p.hn_total_comments)}c` : ''}`;
      const tip = `${p.hn_story_count} HN ${p.hn_story_count === 1 ? 'story' : 'stories'} · peak ${formatNumber(p.hn_max_points)} pts · ${formatNumber(p.hn_total_comments || 0)} comments`;
      if (p.hn_top_url) {
        return `<td class="num-col"><a class="badge badge-hn" href="${escapeHtml(p.hn_top_url)}" target="_blank" rel="noopener noreferrer" title="${escapeHtml(tip)}" data-stop-row="1">${escapeHtml(text)}</a></td>`;
      }
      return `<td class="num-col"><span class="badge badge-hn" title="${escapeHtml(tip)}">${escapeHtml(text)}</span></td>`;
    }
    case 'papers':
      return p.paper_count > 0
        ? `<td class="num-col num"><span class="badge badge-neutral">${formatNumber(p.paper_count)}</span></td>`
        : `<td class="num-col num"><span class="muted-dash">-</span></td>`;
    case 'citations':
      return p.linked_citations != null
        ? `<td class="num-col num" title="${escapeHtml(formatNumber(p.linked_citations))} combined citations across linked papers">${escapeHtml(formatCompactNumber(p.linked_citations))}</td>`
        : `<td class="num-col num"><span class="muted-dash">-</span></td>`;
    case 'license':
      return p.license && p.license !== 'Unspecified'
        ? `<td><span class="badge badge-neutral">${escapeHtml(p.license)}</span></td>`
        : `<td><span class="muted-dash">-</span></td>`;
    case 'tags': {
      const tags = Array.isArray(p.tags) ? p.tags : [];
      if (tags.length === 0) return `<td><span class="muted-dash">-</span></td>`;
      const visible = tags.slice(0, 3);
      const rest = tags.length - visible.length;
      return `<td><div class="tags-cell">${visible
        .map(
          (t) => `<button type="button" class="tag-btn ${selectedTagSet.has(t) ? 'is-active' : ''}" data-proj-tag-chip="${escapeHtml(t)}" data-stop-row="1">${escapeHtml(t)}</button>`
        )
        .join('')}${rest > 0 ? `<span class="tag-more" title="${escapeHtml(tags.slice(3).join(', '))}">+${rest}</span>` : ''}</div></td>`;
    }
    default:
      return `<td>-</td>`;
  }
}

/* -------------------------------------------------------------------------- */
/* Tab 2: Papers & Essays                                                     */
/* -------------------------------------------------------------------------- */

function syncPaperControlsUI() {
  const w = state.papers;
  document.querySelectorAll('#paper-kind-seg .seg-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.kind === w.kind);
  });

  if ($('paper-search').value !== w.q) $('paper-search').value = w.q;
  $('paper-search-clear').classList.toggle('hidden', !w.q);

  const syncSelect = (id, val) => {
    const el = $(id);
    if (el.value !== String(val)) el.value = String(val);
    el.classList.toggle('is-filtered', Boolean(val) && String(val) !== '0');
  };
  syncSelect('paper-theme', w.theme);
  syncSelect('paper-year', w.year);
  syncSelect('paper-acat', w.arxivCat);
  syncSelect('paper-cites', w.minCitations);

  const linkedBtn = $('paper-linked-btn');
  linkedBtn.classList.toggle('active', Boolean(w.hasProject));
  linkedBtn.setAttribute('aria-pressed', String(Boolean(w.hasProject)));

  const tagBtn = $('paper-tags-btn');
  tagBtn.textContent = w.tags.length > 0 ? `${w.tags.length} tag${w.tags.length > 1 ? 's' : ''} selected` : 'All tags';
  tagBtn.classList.toggle('is-filtered', w.tags.length > 0);
}

function hasActivePaperFilters() {
  const w = state.papers;
  return Boolean(
    w.kind !== 'all' ||
      w.q.trim() ||
      w.theme ||
      w.year ||
      w.arxivCat ||
      w.minCitations > 0 ||
      w.hasProject ||
      w.tags.length > 0
  );
}

function renderPaperActivePills() {
  const w = state.papers;
  const pills = [];
  if (w.theme) {
    const t = themeById.get(w.theme);
    pills.push({ label: `Theme: ${t ? t.label : w.theme}`, clear: 'theme' });
  }
  if (w.year) pills.push({ label: `Year: ${w.year}`, clear: 'year' });
  if (w.arxivCat) pills.push({ label: `arXiv: ${w.arxivCat}`, clear: 'arxivCat' });
  if (w.minCitations > 0) pills.push({ label: `${formatNumber(w.minCitations)}+ citations`, clear: 'minCitations' });
  if (w.hasProject) pills.push({ label: 'Has Linked Project', clear: 'hasProject' });
  for (const tag of w.tags) {
    pills.push({ label: `#${tag}`, clear: `tag:${tag}` });
  }

  $('paper-active-pills').innerHTML = pills
    .map(
      (pill) => `<span class="filter-pill">${escapeHtml(pill.label)} <button type="button" data-clear-paper-pill="${escapeHtml(pill.clear)}" aria-label="Remove filter ${escapeHtml(pill.label)}">&times;</button></span>`
    )
    .join('');

  $('paper-reset-btn').classList.toggle('hidden', !hasActivePaperFilters());
}

function renderPapersTab() {
  syncPaperControlsUI();

  const allPapers = DATA.papers || [];
  const filtered = filterPapers(allPapers, state.papers);
  const sorted = sortPapers(filtered, state.papers.sortBy, state.papers.sortDir);
  currentFilteredPapers = sorted;

  const pageData = paginate(sorted, state.papers.page, state.papers.pageSize);
  state.papers.page = pageData.page;

  $('paper-match-count').textContent = `Showing ${formatNumber(sorted.length)} of ${formatNumber(allPapers.length)} works`;
  renderPaperActivePills();

  // Table Head
  $('paper-thead').innerHTML = `<tr>${PAPER_TABLE_COLUMNS.map((c) => {
    const isSorted = state.papers.sortBy === c.key;
    const arrow = isSorted ? (state.papers.sortDir === 'asc' ? '▲' : '▼') : '↕';
    const ariaSort = isSorted ? (state.papers.sortDir === 'asc' ? 'ascending' : 'descending') : 'none';
    const classes = [c.sortable ? 'sortable' : '', isSorted ? 'sorted' : '', c.numeric ? 'num-col' : '']
      .filter(Boolean)
      .join(' ');
    return `<th class="${classes}" ${c.sortable ? `data-paper-sort="${c.key}" tabindex="0" aria-sort="${ariaSort}"` : ''}>${escapeHtml(c.label)}${c.sortable ? `<span class="sort-ind" aria-hidden="true">${arrow}</span>` : ''}</th>`;
  }).join('')}</tr>`;

  // Table Body
  if (pageData.items.length === 0) {
    $('paper-tbody').innerHTML = `<tr><td colspan="${PAPER_TABLE_COLUMNS.length}">
      <div class="empty-state">
        <h3>No matching papers or essays</h3>
        <p>Adjust your filters or clear the search box to explore all works.</p>
        <button type="button" class="btn btn-primary btn-sm" data-action="reset-papers">Reset all filters</button>
      </div>
    </td></tr>`;
  } else {
    const selectedTagSet = new Set(state.papers.tags);
    const activeDrawerId = state.drawer?.type === 'paper' ? state.drawer.id : null;

    $('paper-tbody').innerHTML = pageData.items
      .map((w) => {
        const isSelected = activeDrawerId === w.id;
        const themeObj = themeById.get(w.theme);
        const themeLabel = themeObj ? themeObj.label : w.theme;
        const extLink = w.url
          ? `<a class="ext-icon" href="${escapeHtml(w.url)}" target="_blank" rel="noopener noreferrer" title="Open ${escapeHtml(w.url)}" data-stop-row="1">${externalLinkSvg()}</a>`
          : '';
        const arxivBadge = w.arxiv_id
          ? `<span class="badge badge-arxiv">arXiv:${escapeHtml(w.arxiv_id)}</span>`
          : '';
        const kindBadge =
          w.kind === 'essay' ? `<span class="badge badge-research">Essay</span>` : '';
        const dateStr = w.submitted ? formatDateShort(w.submitted) : w.year != null ? String(w.year) : '-';

        const citesHtml =
          w.citations != null
            ? `<td class="num-col num" title="${escapeHtml(formatNumber(w.citations))} citations${w.citation_source ? ` via ${w.citation_source}` : ''}">${escapeHtml(formatCompactNumber(w.citations))}</td>`
            : `<td class="num-col num"><span class="muted-dash">-</span></td>`;

        const rateHtml =
          w.citations_per_year != null
            ? `<td class="num-col num">${escapeHtml(formatRate(w.citations_per_year))}</td>`
            : `<td class="num-col num"><span class="muted-dash">-</span></td>`;

        let hnHtml = `<td class="num-col num"><span class="muted-dash">-</span></td>`;
        if (w.hn_story_count > 0 && w.hn_max_points != null) {
          const text = `${formatCompactNumber(w.hn_max_points)} pts`;
          const tip = `${w.hn_story_count} HN ${w.hn_story_count === 1 ? 'story' : 'stories'} · ${formatNumber(w.hn_total_comments || 0)} comments`;
          hnHtml = w.hn_top_url
            ? `<td class="num-col"><a class="badge badge-hn" href="${escapeHtml(w.hn_top_url)}" target="_blank" rel="noopener noreferrer" title="${escapeHtml(tip)}" data-stop-row="1">${escapeHtml(text)}</a></td>`
            : `<td class="num-col"><span class="badge badge-hn" title="${escapeHtml(tip)}">${escapeHtml(text)}</span></td>`;
        }

        const relIds = Array.isArray(w.related) ? w.related : [];
        const projHtml =
          relIds.length > 0
            ? `<div class="tags-cell">${relIds
                .slice(0, 3)
                .map((pid) => {
                  const proj = projectById.get(pid);
                  const label = proj ? proj.name : pid;
                  return `<button type="button" class="proj-jump-btn" data-jump-project="${escapeHtml(pid)}" data-stop-row="1">${escapeHtml(label)}</button>`;
                })
                .join('')}${relIds.length > 3 ? `<span class="tag-more">+${relIds.length - 3}</span>` : ''}</div>`
            : `<span class="muted-dash">-</span>`;

        const tags = Array.isArray(w.tags) ? w.tags : [];
        const tagsHtml =
          tags.length > 0
            ? `<div class="tags-cell">${tags
                .slice(0, 3)
                .map(
                  (t) => `<button type="button" class="tag-btn ${selectedTagSet.has(t) ? 'is-active' : ''}" data-paper-tag-chip="${escapeHtml(t)}" data-stop-row="1">${escapeHtml(t)}</button>`
                )
                .join('')}${tags.length > 3 ? `<span class="tag-more">+${tags.length - 3}</span>` : ''}</div>`
            : `<span class="muted-dash">-</span>`;

        return `<tr data-open-paper="${escapeHtml(w.id)}" class="${isSelected ? 'row-selected' : ''}">
          <td class="cell-paper-main">
            <div class="row-title-line">
              <span class="row-name">${escapeHtml(w.title)}</span>
              ${extLink}
            </div>
            <div class="row-meta-line">
              ${kindBadge}
              ${arxivBadge}
              ${w.venue ? `<span>${escapeHtml(w.venue)}</span>` : ''}
            </div>
            ${w.takeaway ? `<div class="row-summary" title="${escapeHtml(w.takeaway)}">${escapeHtml(w.takeaway)}</div>` : ''}
          </td>
          <td class="num-col num" style="white-space:nowrap">${escapeHtml(dateStr)}</td>
          ${citesHtml}
          ${rateHtml}
          ${hnHtml}
          <td><span class="badge badge-neutral" title="${escapeHtml(themeLabel)}">${escapeHtml(shortTheme(themeLabel))}</span></td>
          <td>${projHtml}</td>
          <td>${tagsHtml}</td>
        </tr>`;
      })
      .join('');
  }

  renderPagination($('paper-pagination'), pageData, 'paper');
}

function shortTheme(label) {
  if (!label) return '-';
  const map = {
    'Language Designs & Calculi': 'Language Designs',
    'Token Efficiency & Empirical PL Studies': 'Token Efficiency',
    'Constrained & Type-Directed Decoding': 'Constrained Decoding',
    'Formal Verification & Vericoding': 'Formal Verification',
    'Capabilities, Effects, IFC & Sandboxing': 'Capabilities & Effects',
    'Classical AOP Foundations': 'Classical AOP',
    'Surveys & Vision Papers': 'Surveys & Vision',
    'Essays & Manifestos': 'Essays & Manifestos',
  };
  return map[label] || label;
}

/* -------------------------------------------------------------------------- */
/* Pagination Component                                                       */
/* -------------------------------------------------------------------------- */

function renderPagination(container, pageData, prefix) {
  const { page, pageSize, total, totalPages, start, end } = pageData;
  const rangeText =
    total === 0
      ? '0 results'
      : `Showing ${formatNumber(start)}–${formatNumber(end)} of ${formatNumber(total)}`;

  const pages = [];
  if (totalPages <= 7) {
    for (let i = 1; i <= totalPages; i += 1) pages.push(i);
  } else {
    pages.push(1);
    if (page > 3) pages.push('…');
    const lo = Math.max(2, page - 1);
    const hi = Math.min(totalPages - 1, page + 1);
    for (let i = lo; i <= hi; i += 1) pages.push(i);
    if (page < totalPages - 2) pages.push('…');
    pages.push(totalPages);
  }

  const pageBtns =
    totalPages > 1
      ? `<button type="button" class="page-btn" data-page-nav="${prefix}:${page - 1}" ${page <= 1 ? 'disabled' : ''}>Prev</button>
         ${pages
           .map((p) =>
             p === '…'
               ? `<span style="padding:0 4px;">…</span>`
               : `<button type="button" class="page-btn ${p === page ? 'active' : ''}" data-page-nav="${prefix}:${p}">${p}</button>`
           )
           .join('')}
         <button type="button" class="page-btn" data-page-nav="${prefix}:${page + 1}" ${page >= totalPages ? 'disabled' : ''}>Next</button>`
      : '';

  container.innerHTML = `
    <span class="num">${escapeHtml(rangeText)}</span>
    <div class="pagination-controls">
      <label class="page-size-wrap">
        <span>Per page</span>
        <select class="page-size-select" data-page-size="${prefix}">
          <option value="50" ${pageSize === 50 ? 'selected' : ''}>50</option>
          <option value="100" ${pageSize === 100 ? 'selected' : ''}>100</option>
          <option value="0" ${pageSize === 0 ? 'selected' : ''}>All</option>
        </select>
      </label>
      ${pageBtns}
    </div>
  `;
}

/* -------------------------------------------------------------------------- */
/* Tab 3: Analytics & SVG Charts                                              */
/* -------------------------------------------------------------------------- */

function renderAnalyticsTab() {
  document.querySelectorAll('#analytics-scope-seg .seg-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.scope === state.analyticsScope);
  });

  const analytics = computeAnalyticsData(DATA, state.analyticsScope);

  $('chart-categories').innerHTML = renderCategoryStackedBar(analytics.byCategory, {
    scope: state.analyticsScope,
  });
  $('chart-years').innerHTML = renderYearTimelineBar(analytics.byYear, {
    scope: state.analyticsScope,
  });
  $('chart-activity').innerHTML = renderActivityDistribution(analytics.byActivity);
  $('chart-stars').innerHTML = renderHorizontalRankingChart(analytics.topStars, {
    action: 'open-project',
    unit: 'stars',
    color: 'var(--chart-primary)',
    labelWidth: 185,
    maxChars: 24,
    ariaLabel: 'Top 15 projects by GitHub stars',
    emptyMessage: 'No GitHub star metrics available for this scope.',
  });
  $('chart-hn').innerHTML = renderHorizontalRankingChart(analytics.topHn, {
    action: 'open-project',
    unit: 'HN pts',
    color: 'var(--chart-hn)',
    labelWidth: 185,
    maxChars: 24,
    ariaLabel: 'Top 15 projects by Hacker News points',
    emptyMessage: 'No Hacker News stories matched in this scope.',
  });
  $('chart-citations').innerHTML = renderHorizontalRankingChart(analytics.topCitedPapers, {
    action: 'open-paper',
    unit: 'citations',
    color: 'var(--chart-cite)',
    labelWidth: 265,
    maxChars: 36,
    ariaLabel: 'Top 15 papers by citation count',
    emptyMessage: 'No paper citation counts available yet.',
  });
  $('chart-tags').innerHTML = renderHorizontalRankingChart(analytics.topTags, {
    action: 'filter-tag',
    unit: 'projects',
    color: 'var(--chart-tag)',
    labelWidth: 185,
    maxChars: 24,
    ariaLabel: 'Top 16 design trends and tags',
    emptyMessage: 'No tag data available.',
  });
}

function handleChartAction(action, value) {
  if (!action || !value) return;
  hideChartTooltip();

  if (action === 'open-project') {
    openDrawer('project', value);
    return;
  }
  if (action === 'open-paper') {
    openDrawer('paper', value);
    return;
  }

  // Filter jumps into Projects tab
  const nextProj = createDefaultProjectState();
  if (state.analyticsScope === 'featured') nextProj.tier = 'featured';
  if (action === 'filter-category') nextProj.category = value;
  else if (action === 'filter-year') nextProj.year = value;
  else if (action === 'filter-activity') nextProj.activity = value;
  else if (action === 'filter-tag') nextProj.tags = [value];

  state.projects = nextProj;
  state.tab = 'projects';
  renderAll();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

/* -------------------------------------------------------------------------- */
/* Slide-over Detail Drawer                                                   */
/* -------------------------------------------------------------------------- */

function getDrawerList(type) {
  if (type === 'project') {
    return currentFilteredProjects.length > 0 ? currentFilteredProjects : DATA?.projects || [];
  }
  return currentFilteredPapers.length > 0 ? currentFilteredPapers : DATA?.papers || [];
}

function openDrawer(type, id, opts = {}) {
  const item = type === 'project' ? projectById.get(id) : paperById.get(id);
  if (!item) return;

  state.drawer = { type, id };
  if (!opts.skipSync) syncUrl();

  const list = getDrawerList(type);
  const idx = list.findIndex((x) => x.id === id);

  $('drawer-prev').disabled = idx <= 0;
  $('drawer-next').disabled = idx === -1 || idx >= list.length - 1;
  $('drawer-pos').textContent = idx >= 0 ? `${formatNumber(idx + 1)} / ${formatNumber(list.length)}` : '';

  $('drawer-body').innerHTML =
    type === 'project' ? renderProjectDrawerBody(item) : renderPaperDrawerBody(item);

  $('drawer-backdrop').classList.remove('hidden');
  $('detail-drawer').classList.remove('hidden');
  $('drawer-body').scrollTop = 0;

  // Highlight selected row in active table
  document.querySelectorAll('.data-table tbody tr.row-selected').forEach((tr) => tr.classList.remove('row-selected'));
  const selector = type === 'project' ? `tr[data-open-project="${CSS.escape(id)}"]` : `tr[data-open-paper="${CSS.escape(id)}"]`;
  const row = document.querySelector(selector);
  if (row) row.classList.add('row-selected');
}

function closeDrawer() {
  if (!state.drawer) return;
  state.drawer = null;
  $('drawer-backdrop').classList.add('hidden');
  $('detail-drawer').classList.add('hidden');
  document.querySelectorAll('.data-table tbody tr.row-selected').forEach((tr) => tr.classList.remove('row-selected'));
  syncUrl();
}

function stepDrawer(delta) {
  if (!state.drawer) return;
  const list = getDrawerList(state.drawer.type);
  const idx = list.findIndex((x) => x.id === state.drawer.id);
  const nextIdx = idx + delta;
  if (idx >= 0 && nextIdx >= 0 && nextIdx < list.length) {
    openDrawer(state.drawer.type, list[nextIdx].id);
  }
}

function renderProjectDrawerBody(p) {
  const cat = categoryById.get(p.category);
  const cls = classificationById.get(p.classification);
  const actMeta = getActivityMeta(p.activity_band);

  const links = [];
  if (p.url) {
    links.push(
      `<a class="btn btn-primary btn-sm" href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer">${p.repo ? 'GitHub Repo' : 'Project Link'} ${externalLinkSvg()}</a>`
    );
  }
  if (p.homepage && p.homepage !== p.url) {
    links.push(
      `<a class="btn btn-subtle btn-sm" href="${escapeHtml(p.homepage)}" target="_blank" rel="noopener noreferrer">Homepage ${externalLinkSvg()}</a>`
    );
  }
  if (p.docs && p.docs !== p.url && p.docs !== p.homepage) {
    links.push(
      `<a class="btn btn-subtle btn-sm" href="${escapeHtml(p.docs)}" target="_blank" rel="noopener noreferrer">Docs ${externalLinkSvg()}</a>`
    );
  }

  const activeSignals = PROJECT_PRESETS.filter((pr) => pr.signal && p.signals && p.signals[pr.signal]);
  const signalsHtml =
    activeSignals.length > 0
      ? `<div class="drawer-section">
          <h3>Research Signals</h3>
          <div class="signal-list">${activeSignals.map((s) => `<span class="signal-pill">${escapeHtml(s.label)}</span>`).join('')}</div>
        </div>`
      : '';

  const delta30 = formatDelta(p.stars_delta_30d);
  const delta7 = formatDelta(p.stars_delta_7d);
  const deltaSub = [delta7 ? `${delta7} (7d)` : '', delta30 ? `${delta30} (30d)` : ''].filter(Boolean).join(' · ');

  const sparkSvg = renderStarSparkline(p.star_history);
  const lastSnap =
    Array.isArray(p.star_history) && p.star_history.length > 0
      ? p.star_history[p.star_history.length - 1]
      : p.stars != null && Array.isArray(DATA?.stats?.snapshot_dates) && DATA.stats.snapshot_dates.length > 0
        ? { date: DATA.stats.snapshot_dates[DATA.stats.snapshot_dates.length - 1], stars: p.stars }
        : null;

  const historyHtml = sparkSvg
    ? `<div class="drawer-section">
        <h3>Star History</h3>
        <div class="sparkline-box">${sparkSvg}</div>
      </div>`
    : lastSnap && lastSnap.stars != null
      ? `<div class="drawer-section">
          <h3>Star History</h3>
          <div class="sparkline-box" style="font-size:12px;color:var(--text-muted);">
            Snapshot recorded <strong class="num">${escapeHtml(lastSnap.date)}</strong> · <strong class="num">${formatNumber(lastSnap.stars)}</strong> stars. Trend sparkline appears once ≥2 dated snapshots accumulate.
          </div>
        </div>`
      : '';

  const tags = Array.isArray(p.tags) ? p.tags : [];
  const tagsHtml =
    tags.length > 0
      ? `<div class="drawer-section">
          <h3>Tags (click to filter)</h3>
          <div class="tags-cell" style="max-width:none;">${tags
            .map(
              (t) => `<button type="button" class="tag-btn" data-drawer-proj-tag="${escapeHtml(t)}">${escapeHtml(t)}</button>`
            )
            .join('')}</div>
        </div>`
      : '';

  const paperIds = Array.isArray(p.papers) ? p.papers : [];
  const linkedPapersHtml =
    paperIds.length > 0
      ? `<div class="drawer-section">
          <h3>Linked Papers (${paperIds.length})</h3>
          <div class="drawer-card-list">${paperIds
            .map((pid) => {
              const w = paperById.get(pid);
              if (!w) {
                return `<div class="sub-card"><div class="sub-card-title">${escapeHtml(pid)}</div></div>`;
              }
              return `<div class="sub-card">
                <div class="sub-card-title">${escapeHtml(w.title)}</div>
                <div class="sub-card-meta">
                  ${w.year != null ? `<span class="num">${escapeHtml(String(w.year))}</span>` : ''}
                  ${w.venue ? `<span>${escapeHtml(w.venue)}</span>` : ''}
                  ${w.arxiv_id ? `<span class="badge badge-arxiv">arXiv:${escapeHtml(w.arxiv_id)}</span>` : ''}
                  ${w.citations != null ? `<span class="num">${formatNumber(w.citations)} citations</span>` : ''}
                </div>
                <div class="sub-card-actions">
                  <button type="button" class="btn btn-subtle btn-sm" data-drawer-open-paper="${escapeHtml(w.id)}">Inspect Paper</button>
                  <button type="button" class="btn btn-subtle btn-sm" data-jump-papers-tab="${escapeHtml(w.id)}">View in Papers Tab</button>
                  ${w.url ? `<a class="btn btn-subtle btn-sm" href="${escapeHtml(w.url)}" target="_blank" rel="noopener noreferrer">Open Paper ${externalLinkSvg()}</a>` : ''}
                </div>
              </div>`;
            })
            .join('')}</div>
        </div>`
      : '';

  const stories = Array.isArray(p.hn_stories)
    ? [...p.hn_stories].sort((a, b) => (b.points || 0) - (a.points || 0))
    : [];
  const hnHtml =
    stories.length > 0
      ? `<div class="drawer-section">
          <h3>Hacker News Discussions (${stories.length})</h3>
          <div class="drawer-card-list">${stories
            .map((s) => {
              const hnUrl = s.url && s.url.includes('news.ycombinator.com')
                ? s.url
                : s.id
                  ? `https://news.ycombinator.com/item?id=${encodeURIComponent(s.id)}`
                  : p.hn_top_url;
              return `<div class="sub-card">
                <div class="sub-card-title">${escapeHtml(s.title || 'Hacker News Discussion')}</div>
                <div class="sub-card-meta">
                  <span class="badge badge-hn">${formatNumber(s.points || 0)} pts</span>
                  <span class="num">${formatNumber(s.num_comments || 0)} comments</span>
                  ${s.created_at ? `<span class="num">${escapeHtml(formatDateShort(s.created_at))}</span>` : ''}
                  ${hnUrl ? `<a href="${escapeHtml(hnUrl)}" target="_blank" rel="noopener noreferrer">Open HN Thread ${externalLinkSvg()}</a>` : ''}
                </div>
              </div>`;
            })
            .join('')}</div>
        </div>`
      : '';

  return `
    <div class="drawer-title-block">
      <h2 id="drawer-title">${escapeHtml(p.name)}</h2>
      <div class="drawer-org">${escapeHtml([p.org_or_author, p.repo].filter(Boolean).join(' · ') || 'Independent / Community')}</div>
      <div class="drawer-badges">
        <span class="badge ${p.tier === 'featured' ? 'badge-featured' : 'badge-watchlist'}">${p.tier === 'featured' ? 'Featured' : 'Watchlist'}</span>
        <span class="cat-pill cat-${escapeHtml(p.category)}">${escapeHtml(cat ? cat.label : p.category)}</span>
        ${cls ? `<span class="badge badge-neutral">${escapeHtml(cls.label)}</span>` : ''}
        ${p.status ? `<span class="badge ${p.status === 'archived' ? 'badge-archived' : p.status === 'research' ? 'badge-research' : 'badge-neutral'}">${escapeHtml(p.status)}</span>` : ''}
        ${p.year != null ? `<span class="badge badge-neutral num">${escapeHtml(String(p.year))}</span>` : ''}
        ${p.license && p.license !== 'Unspecified' ? `<span class="badge badge-neutral">${escapeHtml(p.license)}</span>` : ''}
      </div>
      ${links.length > 0 ? `<div class="drawer-links">${links.join('')}</div>` : ''}
    </div>

    ${p.summary ? `<p class="drawer-summary">${escapeHtml(p.summary)}</p>` : ''}
    ${p.notes ? `<div class="drawer-notes"><strong>Editorial / Watchlist Notes</strong>${escapeHtml(p.notes)}</div>` : ''}

    ${signalsHtml}

    <div class="drawer-section">
      <h3>Repository &amp; Impact Metrics</h3>
      <div class="metrics-grid">
        <div class="metric-box">
          <div class="metric-box-label">GitHub Stars</div>
          <div class="metric-box-value">${escapeHtml(formatNumber(p.stars))}</div>
          <div class="metric-box-sub">${escapeHtml(deltaSub || (p.repo ? p.repo : 'No GitHub repo'))}</div>
        </div>
        <div class="metric-box">
          <div class="metric-box-label">Forks &amp; Fork Ratio</div>
          <div class="metric-box-value">${escapeHtml(formatNumber(p.forks))}</div>
          <div class="metric-box-sub">${p.fork_star_ratio != null ? `${formatPercent(p.fork_star_ratio)} fork/star ratio` : '-'}</div>
        </div>
        <div class="metric-box">
          <div class="metric-box-label">Open Issues</div>
          <div class="metric-box-value">${escapeHtml(formatNumber(p.open_issues))}</div>
          <div class="metric-box-sub">${p.archived ? 'Repository archived' : p.repo ? 'Tracked on GitHub' : '-'}</div>
        </div>
        <div class="metric-box">
          <div class="metric-box-label">Last Push</div>
          <div class="metric-box-value" style="font-size:14px;">
            <span class="activity-cell"><span class="activity-dot dot-${escapeHtml(p.activity_band || 'no-repo')}"></span>${escapeHtml(p.pushed_at ? formatDateShort(p.pushed_at) : '-')}</span>
          </div>
          <div class="metric-box-sub">${escapeHtml(p.days_since_push != null ? `${formatRelativeDays(p.days_since_push)} · ${actMeta.label}` : actMeta.label)}</div>
        </div>
      </div>
    </div>

    ${historyHtml}
    ${tagsHtml}
    ${linkedPapersHtml}
    ${hnHtml}
  `;
}

function renderPaperDrawerBody(w) {
  const theme = themeById.get(w.theme);
  const links = [];
  if (w.url) {
    links.push(
      `<a class="btn btn-primary btn-sm" href="${escapeHtml(w.url)}" target="_blank" rel="noopener noreferrer">${w.arxiv_id ? 'Open on arXiv' : 'Read Work'} ${externalLinkSvg()}</a>`
    );
  }
  if (w.citation_url) {
    links.push(
      `<a class="btn btn-subtle btn-sm" href="${escapeHtml(w.citation_url)}" target="_blank" rel="noopener noreferrer">Citation Source (${escapeHtml(w.citation_source || 'External')}) ${externalLinkSvg()}</a>`
    );
  }

  const authorsStr = Array.isArray(w.authors) && w.authors.length > 0 ? w.authors.join(', ') : '';

  const relIds = Array.isArray(w.related) ? w.related : [];
  const linkedProjectsHtml =
    relIds.length > 0
      ? `<div class="drawer-section">
          <h3>Linked Projects (${relIds.length})</h3>
          <div class="drawer-card-list">${relIds
            .map((pid) => {
              const proj = projectById.get(pid);
              if (!proj) {
                return `<div class="sub-card"><div class="sub-card-title">${escapeHtml(pid)}</div></div>`;
              }
              const cat = categoryById.get(proj.category);
              return `<div class="sub-card">
                <div class="sub-card-title">${escapeHtml(proj.name)}</div>
                <div class="sub-card-meta">
                  <span class="badge ${proj.tier === 'featured' ? 'badge-featured' : 'badge-watchlist'}">${proj.tier === 'featured' ? 'Featured' : 'Watchlist'}</span>
                  ${cat ? `<span class="cat-pill cat-${escapeHtml(proj.category)}">${escapeHtml(cat.short)}</span>` : ''}
                  ${proj.stars != null ? `<span class="num">${formatNumber(proj.stars)} stars</span>` : ''}
                </div>
                <div class="sub-card-actions">
                  <button type="button" class="btn btn-subtle btn-sm" data-drawer-open-project="${escapeHtml(proj.id)}">Open Project Drawer</button>
                  ${proj.url ? `<a class="btn btn-subtle btn-sm" href="${escapeHtml(proj.url)}" target="_blank" rel="noopener noreferrer">Repo ${externalLinkSvg()}</a>` : ''}
                </div>
              </div>`;
            })
            .join('')}</div>
        </div>`
      : '';

  const tags = Array.isArray(w.tags) ? w.tags : [];
  const tagsHtml =
    tags.length > 0
      ? `<div class="drawer-section">
          <h3>Tags (click to filter)</h3>
          <div class="tags-cell" style="max-width:none;">${tags
            .map(
              (t) => `<button type="button" class="tag-btn" data-drawer-paper-tag="${escapeHtml(t)}">${escapeHtml(t)}</button>`
            )
            .join('')}</div>
        </div>`
      : '';

  const stories = Array.isArray(w.hn_stories)
    ? [...w.hn_stories].sort((a, b) => (b.points || 0) - (a.points || 0))
    : [];
  const hnHtml =
    stories.length > 0
      ? `<div class="drawer-section">
          <h3>Hacker News Discussions (${stories.length})</h3>
          <div class="drawer-card-list">${stories
            .map((s) => {
              const hnUrl = s.url && s.url.includes('news.ycombinator.com')
                ? s.url
                : s.id
                  ? `https://news.ycombinator.com/item?id=${encodeURIComponent(s.id)}`
                  : w.hn_top_url;
              return `<div class="sub-card">
                <div class="sub-card-title">${escapeHtml(s.title || 'Hacker News Discussion')}</div>
                <div class="sub-card-meta">
                  <span class="badge badge-hn">${formatNumber(s.points || 0)} pts</span>
                  <span class="num">${formatNumber(s.num_comments || 0)} comments</span>
                  ${s.created_at ? `<span class="num">${escapeHtml(formatDateShort(s.created_at))}</span>` : ''}
                  ${hnUrl ? `<a href="${escapeHtml(hnUrl)}" target="_blank" rel="noopener noreferrer">Open HN Thread ${externalLinkSvg()}</a>` : ''}
                </div>
              </div>`;
            })
            .join('')}</div>
        </div>`
      : '';

  return `
    <div class="drawer-title-block">
      <h2 id="drawer-title">${escapeHtml(w.title)}</h2>
      ${authorsStr ? `<div class="drawer-org">${escapeHtml(authorsStr)}</div>` : ''}
      <div class="drawer-badges">
        <span class="badge ${w.kind === 'essay' ? 'badge-research' : 'badge-featured'}">${w.kind === 'essay' ? 'Essay / Manifesto' : 'Academic Paper'}</span>
        ${theme ? `<span class="badge badge-neutral">${escapeHtml(theme.label)}</span>` : ''}
        ${w.venue ? `<span class="badge badge-neutral">${escapeHtml(w.venue)}</span>` : ''}
        ${w.arxiv_id ? `<span class="badge badge-arxiv">arXiv:${escapeHtml(w.arxiv_id)}</span>` : ''}
        ${w.primary_category ? `<span class="badge badge-arxiv">${escapeHtml(w.primary_category)}</span>` : ''}
      </div>
      ${links.length > 0 ? `<div class="drawer-links">${links.join('')}</div>` : ''}
    </div>

    ${w.takeaway ? `<div class="drawer-notes"><strong>Key Takeaway</strong>${escapeHtml(w.takeaway)}</div>` : ''}

    <div class="drawer-section">
      <h3>Bibliographic &amp; Citation Metrics</h3>
      <div class="metrics-grid">
        <div class="metric-box">
          <div class="metric-box-label">Citations</div>
          <div class="metric-box-value">${escapeHtml(formatNumber(w.citations))}</div>
          <div class="metric-box-sub">${escapeHtml(w.citation_source ? `Source: ${w.citation_source}` : 'Citation count unavailable')}</div>
        </div>
        <div class="metric-box">
          <div class="metric-box-label">Citations / Year</div>
          <div class="metric-box-value">${escapeHtml(formatRate(w.citations_per_year))}</div>
          <div class="metric-box-sub">Annualized citation velocity</div>
        </div>
        <div class="metric-box">
          <div class="metric-box-label">Published / Submitted</div>
          <div class="metric-box-value" style="font-size:15px;">${escapeHtml(w.submitted ? formatDateShort(w.submitted) : w.year != null ? String(w.year) : '-')}</div>
          <div class="metric-box-sub">${escapeHtml(w.primary_category ? `Primary category: ${w.primary_category}` : `Year: ${w.year ?? '-'}`)}</div>
        </div>
        <div class="metric-box">
          <div class="metric-box-label">Hacker News Peak</div>
          <div class="metric-box-value">${w.hn_story_count > 0 && w.hn_max_points != null ? `${formatNumber(w.hn_max_points)} pts` : '-'}</div>
          <div class="metric-box-sub">${w.hn_story_count > 0 ? `${w.hn_story_count} ${w.hn_story_count === 1 ? 'story' : 'stories'} · ${formatNumber(w.hn_total_comments || 0)} comments` : 'No matched threads'}</div>
        </div>
      </div>
    </div>

    ${linkedProjectsHtml}
    ${tagsHtml}
    ${hnHtml}
  `;
}

/* -------------------------------------------------------------------------- */
/* Floating SVG Tooltip                                                       */
/* -------------------------------------------------------------------------- */

function showChartTooltip(text, clientX, clientY) {
  const tip = $('chart-tooltip');
  tip.textContent = text;
  tip.classList.remove('hidden');
  const pad = 14;
  const rect = tip.getBoundingClientRect();
  let left = clientX + pad;
  let top = clientY + pad;
  if (left + rect.width > window.innerWidth - 10) {
    left = Math.max(10, clientX - rect.width - pad);
  }
  if (top + rect.height > window.innerHeight - 10) {
    top = Math.max(10, clientY - rect.height - pad);
  }
  tip.style.left = `${left}px`;
  tip.style.top = `${top}px`;
}

function hideChartTooltip() {
  $('chart-tooltip').classList.add('hidden');
}

/* -------------------------------------------------------------------------- */
/* Event Wiring                                                               */
/* -------------------------------------------------------------------------- */

function bindStaticEvents() {
  // Theme toggle
  $('theme-toggle').addEventListener('click', toggleTheme);

  // Main tabs
  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      state.tab = btn.dataset.tab;
      closeAllPopovers();
      renderAll();
    });
  });

  // Projects: Tier segmented control
  $('proj-tier-seg').addEventListener('click', (e) => {
    const btn = e.target.closest('.seg-btn');
    if (!btn) return;
    state.projects.tier = btn.dataset.tier;
    state.projects.page = 1;
    renderAll();
  });

  // Projects: Search
  $('proj-search').addEventListener('input', (e) => {
    state.projects.q = e.target.value;
    state.projects.page = 1;
    renderAll();
  });
  $('proj-search-clear').addEventListener('click', () => {
    state.projects.q = '';
    state.projects.page = 1;
    renderAll();
    $('proj-search').focus();
  });

  // Projects: Presets
  $('proj-presets').addEventListener('click', (e) => {
    const btn = e.target.closest('.preset-chip');
    if (!btn) return;
    const id = btn.dataset.preset;
    const set = new Set(state.projects.presets);
    if (set.has(id)) set.delete(id);
    else set.add(id);
    state.projects.presets = [...set];
    state.projects.page = 1;
    renderAll();
  });

  // Projects: Selects
  const bindProjSelect = (id, key, transform = (v) => v) => {
    $(id).addEventListener('change', (e) => {
      state.projects[key] = transform(e.target.value);
      state.projects.page = 1;
      renderAll();
    });
  };
  bindProjSelect('proj-cat', 'category');
  bindProjSelect('proj-cls', 'classification');
  bindProjSelect('proj-act', 'activity');
  bindProjSelect('proj-status', 'status');
  bindProjSelect('proj-year', 'year');
  bindProjSelect('proj-stars', 'minStars', (v) => Number(v) || 0);
  bindProjSelect('proj-license', 'license');

  // Projects: Column chooser & Density & Export
  $('proj-cols-btn').addEventListener('click', (e) => {
    e.stopPropagation();
    const menu = $('proj-cols-menu');
    const willOpen = menu.classList.contains('hidden');
    closeAllPopovers();
    if (willOpen) {
      menu.classList.remove('hidden');
      $('proj-cols-btn').setAttribute('aria-expanded', 'true');
    }
  });
  $('proj-cols-menu').addEventListener('change', (e) => {
    const key = e.target.dataset.colToggle;
    if (!key) return;
    visibleCols[key] = e.target.checked;
    saveVisibleCols();
    renderProjectsTab();
  });

  $('proj-density-btn').addEventListener('click', () => {
    density = density === 'compact' ? 'comfortable' : 'compact';
    saveDensity();
    applyDensityUI();
  });

  $('proj-export-csv').addEventListener('click', () => {
    downloadFile(projectsToCsv(currentFilteredProjects), 'agentic-languages-projects.csv', 'text/csv;charset=utf-8');
  });
  $('proj-export-json').addEventListener('click', () => {
    downloadFile(toJsonExport(currentFilteredProjects), 'agentic-languages-projects.json', 'application/json;charset=utf-8');
  });

  // Projects: Tag picker popover
  $('proj-tags-btn').addEventListener('click', (e) => {
    e.stopPropagation();
    const menu = $('proj-tags-menu');
    const willOpen = menu.classList.contains('hidden');
    closeAllPopovers();
    if (willOpen) {
      renderTagPicker('proj-tags-list', allProjectTags, state.projects.tags, $('proj-tags-filter').value, 'proj-tag-check');
      menu.classList.remove('hidden');
      $('proj-tags-btn').setAttribute('aria-expanded', 'true');
      $('proj-tags-filter').focus();
    }
  });
  $('proj-tags-filter').addEventListener('input', (e) => {
    renderTagPicker('proj-tags-list', allProjectTags, state.projects.tags, e.target.value, 'proj-tag-check');
  });
  $('proj-tags-list').addEventListener('change', (e) => {
    const tag = e.target.dataset.projTagCheck;
    if (!tag) return;
    toggleProjectTag(tag);
  });

  // Projects: Active pills & reset
  $('proj-active-pills').addEventListener('click', (e) => {
    const btn = e.target.closest('[data-clear-proj-pill]');
    if (!btn) return;
    const key = btn.dataset.clearProjPill;
    if (key.startsWith('tag:')) {
      const t = key.slice(4);
      state.projects.tags = state.projects.tags.filter((x) => x !== t);
    } else if (key === 'minStars') {
      state.projects.minStars = 0;
    } else {
      state.projects[key] = '';
    }
    state.projects.page = 1;
    renderAll();
  });

  $('proj-reset-btn').addEventListener('click', resetProjectFilters);

  // Projects: Table sort & row/tag clicks
  $('proj-thead').addEventListener('click', (e) => {
    const th = e.target.closest('[data-proj-sort]');
    if (th) handleProjectSort(th.dataset.projSort);
  });
  $('proj-thead').addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      const th = e.target.closest('[data-proj-sort]');
      if (th) {
        e.preventDefault();
        handleProjectSort(th.dataset.projSort);
      }
    }
  });
  $('proj-tbody').addEventListener('click', (e) => {
    if (e.target.closest('[data-action="reset-projects"]')) {
      resetProjectFilters();
      return;
    }
    const tagChip = e.target.closest('[data-proj-tag-chip]');
    if (tagChip) {
      e.stopPropagation();
      toggleProjectTag(tagChip.dataset.projTagChip);
      return;
    }
    if (e.target.closest('[data-stop-row]')) return;
    const tr = e.target.closest('tr[data-open-project]');
    if (tr) openDrawer('project', tr.dataset.openProject);
  });

  // Papers: Kind segmented control
  $('paper-kind-seg').addEventListener('click', (e) => {
    const btn = e.target.closest('.seg-btn');
    if (!btn) return;
    state.papers.kind = btn.dataset.kind;
    state.papers.page = 1;
    renderAll();
  });

  // Papers: Search
  $('paper-search').addEventListener('input', (e) => {
    state.papers.q = e.target.value;
    state.papers.page = 1;
    renderAll();
  });
  $('paper-search-clear').addEventListener('click', () => {
    state.papers.q = '';
    state.papers.page = 1;
    renderAll();
    $('paper-search').focus();
  });

  // Papers: Selects & Linked toggle
  const bindPaperSelect = (id, key, transform = (v) => v) => {
    $(id).addEventListener('change', (e) => {
      state.papers[key] = transform(e.target.value);
      state.papers.page = 1;
      renderAll();
    });
  };
  bindPaperSelect('paper-theme', 'theme');
  bindPaperSelect('paper-year', 'year');
  bindPaperSelect('paper-acat', 'arxivCat');
  bindPaperSelect('paper-cites', 'minCitations', (v) => Number(v) || 0);

  $('paper-linked-btn').addEventListener('click', () => {
    state.papers.hasProject = !state.papers.hasProject;
    state.papers.page = 1;
    renderAll();
  });

  $('paper-export-csv').addEventListener('click', () => {
    downloadFile(papersToCsv(currentFilteredPapers), 'agentic-languages-papers.csv', 'text/csv;charset=utf-8');
  });
  $('paper-export-json').addEventListener('click', () => {
    downloadFile(toJsonExport(currentFilteredPapers), 'agentic-languages-papers.json', 'application/json;charset=utf-8');
  });

  // Papers: Tag picker
  $('paper-tags-btn').addEventListener('click', (e) => {
    e.stopPropagation();
    const menu = $('paper-tags-menu');
    const willOpen = menu.classList.contains('hidden');
    closeAllPopovers();
    if (willOpen) {
      renderTagPicker('paper-tags-list', allPaperTags, state.papers.tags, $('paper-tags-filter').value, 'paper-tag-check');
      menu.classList.remove('hidden');
      $('paper-tags-btn').setAttribute('aria-expanded', 'true');
      $('paper-tags-filter').focus();
    }
  });
  $('paper-tags-filter').addEventListener('input', (e) => {
    renderTagPicker('paper-tags-list', allPaperTags, state.papers.tags, e.target.value, 'paper-tag-check');
  });
  $('paper-tags-list').addEventListener('change', (e) => {
    const tag = e.target.dataset.paperTagCheck;
    if (!tag) return;
    togglePaperTag(tag);
  });

  // Papers: Active pills & reset
  $('paper-active-pills').addEventListener('click', (e) => {
    const btn = e.target.closest('[data-clear-paper-pill]');
    if (!btn) return;
    const key = btn.dataset.clearPaperPill;
    if (key.startsWith('tag:')) {
      const t = key.slice(4);
      state.papers.tags = state.papers.tags.filter((x) => x !== t);
    } else if (key === 'minCitations') {
      state.papers.minCitations = 0;
    } else if (key === 'hasProject') {
      state.papers.hasProject = false;
    } else {
      state.papers[key] = '';
    }
    state.papers.page = 1;
    renderAll();
  });
  $('paper-reset-btn').addEventListener('click', resetPaperFilters);

  // Papers: Table sort & clicks
  $('paper-thead').addEventListener('click', (e) => {
    const th = e.target.closest('[data-paper-sort]');
    if (th) handlePaperSort(th.dataset.paperSort);
  });
  $('paper-thead').addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      const th = e.target.closest('[data-paper-sort]');
      if (th) {
        e.preventDefault();
        handlePaperSort(th.dataset.paperSort);
      }
    }
  });
  $('paper-tbody').addEventListener('click', (e) => {
    if (e.target.closest('[data-action="reset-papers"]')) {
      resetPaperFilters();
      return;
    }
    const jumpProj = e.target.closest('[data-jump-project]');
    if (jumpProj) {
      e.stopPropagation();
      openDrawer('project', jumpProj.dataset.jumpProject);
      return;
    }
    const tagChip = e.target.closest('[data-paper-tag-chip]');
    if (tagChip) {
      e.stopPropagation();
      togglePaperTag(tagChip.dataset.paperTagChip);
      return;
    }
    if (e.target.closest('[data-stop-row]')) return;
    const tr = e.target.closest('tr[data-open-paper]');
    if (tr) openDrawer('paper', tr.dataset.openPaper);
  });

  // Pagination (delegated on document for both tables)
  ['proj-pagination', 'paper-pagination'].forEach((id) => {
    $(id).addEventListener('click', (e) => {
      const btn = e.target.closest('[data-page-nav]');
      if (!btn || btn.disabled) return;
      const [prefix, pageStr] = btn.dataset.pageNav.split(':');
      const target = Number(pageStr);
      if (prefix === 'proj') state.projects.page = target;
      else state.papers.page = target;
      renderAll();
    });
    $(id).addEventListener('change', (e) => {
      const sel = e.target.closest('[data-page-size]');
      if (!sel) return;
      const prefix = sel.dataset.pageSize;
      const size = Number(sel.value);
      if (prefix === 'proj') {
        state.projects.pageSize = size;
        state.projects.page = 1;
      } else {
        state.papers.pageSize = size;
        state.papers.page = 1;
      }
      renderAll();
    });
  });

  // Analytics: Scope toggle & interactive SVG delegation
  $('analytics-scope-seg').addEventListener('click', (e) => {
    const btn = e.target.closest('.seg-btn');
    if (!btn) return;
    state.analyticsScope = btn.dataset.scope;
    renderAll();
  });

  const analyticsPanel = $('panel-analytics');
  analyticsPanel.addEventListener('click', (e) => {
    const target = e.target.closest('[data-action][data-value]');
    if (target) handleChartAction(target.dataset.action, target.dataset.value);
  });
  analyticsPanel.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      const target = e.target.closest('[data-action][data-value]');
      if (target) {
        e.preventDefault();
        handleChartAction(target.dataset.action, target.dataset.value);
      }
    }
  });
  analyticsPanel.addEventListener('mousemove', (e) => {
    const target = e.target.closest('[data-tooltip]');
    if (target && target.dataset.tooltip) {
      showChartTooltip(target.dataset.tooltip, e.clientX, e.clientY);
    } else {
      hideChartTooltip();
    }
  });
  analyticsPanel.addEventListener('mouseleave', hideChartTooltip);

  // Drawer interactions
  $('drawer-backdrop').addEventListener('click', closeDrawer);
  $('drawer-close').addEventListener('click', closeDrawer);
  $('drawer-prev').addEventListener('click', () => stepDrawer(-1));
  $('drawer-next').addEventListener('click', () => stepDrawer(1));

  $('drawer-copy-link').addEventListener('click', async () => {
    const btn = $('drawer-copy-link');
    try {
      await navigator.clipboard.writeText(window.location.href);
      btn.textContent = 'Copied!';
    } catch (_) {
      btn.textContent = 'URL Ready';
    }
    setTimeout(() => {
      btn.textContent = 'Copy Link';
    }, 1500);
  });

  $('drawer-body').addEventListener('click', (e) => {
    const pTag = e.target.closest('[data-drawer-proj-tag]');
    if (pTag) {
      const tag = pTag.dataset.drawerProjTag;
      if (!state.projects.tags.includes(tag)) {
        state.projects.tags = [...state.projects.tags, tag];
      }
      state.projects.page = 1;
      state.tab = 'projects';
      closeDrawer();
      renderAll();
      return;
    }
    const wTag = e.target.closest('[data-drawer-paper-tag]');
    if (wTag) {
      const tag = wTag.dataset.drawerPaperTag;
      if (!state.papers.tags.includes(tag)) {
        state.papers.tags = [...state.papers.tags, tag];
      }
      state.papers.page = 1;
      state.tab = 'papers';
      closeDrawer();
      renderAll();
      return;
    }
    const openPaperBtn = e.target.closest('[data-drawer-open-paper]');
    if (openPaperBtn) {
      openDrawer('paper', openPaperBtn.dataset.drawerOpenPaper);
      return;
    }
    const openProjBtn = e.target.closest('[data-drawer-open-project]');
    if (openProjBtn) {
      openDrawer('project', openProjBtn.dataset.drawerOpenProject);
      return;
    }
    const jumpPapersTab = e.target.closest('[data-jump-papers-tab]');
    if (jumpPapersTab) {
      const paper = paperById.get(jumpPapersTab.dataset.jumpPapersTab);
      state.papers = createDefaultPaperState();
      if (paper) state.papers.q = paper.arxiv_id || paper.title;
      state.tab = 'papers';
      closeDrawer();
      renderAll();
    }
  });

  // Click outside closes popovers
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.popover-anchor')) {
      closeAllPopovers();
    }
  });

  // Global keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    const activeTag = document.activeElement ? document.activeElement.tagName : '';
    const isTyping = activeTag === 'INPUT' || activeTag === 'TEXTAREA' || activeTag === 'SELECT';

    if (e.key === 'Escape') {
      closeAllPopovers();
      if (state.drawer) closeDrawer();
      return;
    }

    if (e.key === '/' && !isTyping && !e.metaKey && !e.ctrlKey && !e.altKey) {
      if (state.tab === 'projects') {
        e.preventDefault();
        $('proj-search').focus();
      } else if (state.tab === 'papers') {
        e.preventDefault();
        $('paper-search').focus();
      }
      return;
    }

    if (state.drawer && !isTyping) {
      if (e.key === 'ArrowLeft') {
        e.preventDefault();
        stepDrawer(-1);
      } else if (e.key === 'ArrowRight') {
        e.preventDefault();
        stepDrawer(1);
      }
    }
  });
}

function toggleProjectTag(tag) {
  const set = new Set(state.projects.tags);
  if (set.has(tag)) set.delete(tag);
  else set.add(tag);
  state.projects.tags = [...set];
  state.projects.page = 1;
  renderAll();
}

function togglePaperTag(tag) {
  const set = new Set(state.papers.tags);
  if (set.has(tag)) set.delete(tag);
  else set.add(tag);
  state.papers.tags = [...set];
  state.papers.page = 1;
  renderAll();
}

function resetProjectFilters() {
  const prevSort = state.projects.sortBy;
  const prevDir = state.projects.sortDir;
  const prevSize = state.projects.pageSize;
  state.projects = createDefaultProjectState();
  state.projects.sortBy = prevSort;
  state.projects.sortDir = prevDir;
  state.projects.pageSize = prevSize;
  renderAll();
}

function resetPaperFilters() {
  const prevSort = state.papers.sortBy;
  const prevDir = state.papers.sortDir;
  const prevSize = state.papers.pageSize;
  state.papers = createDefaultPaperState();
  state.papers.sortBy = prevSort;
  state.papers.sortDir = prevDir;
  state.papers.pageSize = prevSize;
  renderAll();
}

function handleProjectSort(colKey) {
  if (state.projects.sortBy === colKey) {
    state.projects.sortDir = state.projects.sortDir === 'asc' ? 'desc' : 'asc';
  } else {
    const colDef = PROJECT_TABLE_COLUMNS.find((c) => c.key === colKey);
    state.projects.sortBy = colKey;
    state.projects.sortDir = colDef?.defaultDir || 'desc';
  }
  state.projects.page = 1;
  renderAll();
}

function handlePaperSort(colKey) {
  if (state.papers.sortBy === colKey) {
    state.papers.sortDir = state.papers.sortDir === 'asc' ? 'desc' : 'asc';
  } else {
    const colDef = PAPER_TABLE_COLUMNS.find((c) => c.key === colKey);
    state.papers.sortBy = colKey;
    state.papers.sortDir = colDef?.defaultDir || 'desc';
  }
  state.papers.page = 1;
  renderAll();
}

init();
