import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import {
  PROJECT_PRESETS,
  VALID_PAPER_SORTS,
  VALID_PROJECT_SORTS,
  computeAnalyticsData,
  createDefaultPaperState,
  createDefaultProjectState,
  createDefaultState,
  escapeCsvCell,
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

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REAL_EXPLORER_PATH = path.join(__dirname, 'data', 'explorer.json');

/* -------------------------------------------------------------------------- */
/* Synthetic Fixtures                                                         */
/* -------------------------------------------------------------------------- */

const SAMPLE_PROJECTS = [
  {
    id: 'zerolang',
    name: 'Zerolang',
    category: 'token-efficient-ai-first',
    classification: 'built-for-agents',
    tier: 'featured',
    status: 'experimental',
    year: 2026,
    license: 'Apache-2.0',
    org_or_author: 'Vercel Labs',
    url: 'https://github.com/vercel-labs/zerolang',
    repo: 'vercel-labs/zerolang',
    homepage: 'https://zerolang.ai/',
    docs: null,
    summary: 'Graph-native language with structural patches, "quoted" notes.',
    notes: 'High interest in 2026',
    tags: ['graph-native', 'ast-first', 'capabilities'],
    papers: ['paper-a'],
    stars: 5471,
    forks: 351,
    open_issues: 138,
    pushed_at: '2026-11-25T10:00:00Z',
    archived: false,
    days_since_push: 5,
    activity_band: 'active-30d',
    fork_star_ratio: 0.064,
    stars_delta_7d: 120,
    stars_delta_30d: 450,
    star_history: [
      { date: '2026-11-01', stars: 5021 },
      { date: '2026-11-30', stars: 5471 },
    ],
    hn_story_count: 7,
    hn_max_points: 616,
    hn_total_comments: 327,
    hn_top_url: 'https://news.ycombinator.com/item?id=1',
    hn_stories: [],
    paper_count: 1,
    linked_citations: 120,
    top_paper_citations: 120,
    signals: {
      formal_verification: false,
      capabilities_effects: true,
      token_efficient: true,
      constrained_decoding: false,
      sandbox: false,
    },
  },
  {
    id: 'vera',
    name: 'Vera',
    category: 'formally-verifiable',
    classification: 'built-for-agents',
    tier: 'featured',
    status: 'active',
    year: 2025,
    license: 'MIT',
    org_or_author: 'A. Allan',
    url: 'https://github.com/aallan/vera',
    repo: 'aallan/vera',
    homepage: null,
    docs: null,
    summary: 'Contract-first language with Z3 verification and sandbox execution.',
    notes: null,
    tags: ['formal-verification', 'smt', 'sandbox'],
    papers: ['paper-b'],
    stars: 420,
    forks: 18,
    open_issues: 4,
    pushed_at: '2026-09-10T00:00:00Z',
    archived: false,
    days_since_push: 81,
    activity_band: 'active-90d',
    fork_star_ratio: 0.043,
    stars_delta_7d: null,
    stars_delta_30d: null,
    star_history: [{ date: '2026-11-30', stars: 420 }],
    hn_story_count: 0,
    hn_max_points: null,
    hn_total_comments: 0,
    hn_top_url: null,
    hn_stories: [],
    paper_count: 1,
    linked_citations: 0,
    top_paper_citations: 0,
    signals: {
      formal_verification: true,
      capabilities_effects: false,
      token_efficient: false,
      constrained_decoding: false,
      sandbox: true,
    },
  },
  {
    id: 'legacy-aop',
    name: 'LegacyAOP',
    category: 'classical-aop',
    classification: 'classical-aop',
    tier: 'watchlist',
    status: 'archived',
    year: 2019,
    license: 'Unspecified',
    org_or_author: 'Old Lab',
    url: 'https://example.org/legacy',
    repo: null,
    homepage: null,
    docs: null,
    summary: 'Classical agent-oriented programming calculus with no GitHub repo.',
    notes: 'Historical reference',
    tags: ['constrained-decoding'],
    papers: [],
    stars: null,
    forks: null,
    open_issues: null,
    pushed_at: null,
    archived: true,
    days_since_push: null,
    activity_band: 'no-repo',
    fork_star_ratio: null,
    stars_delta_7d: null,
    stars_delta_30d: null,
    star_history: [],
    hn_story_count: 1,
    hn_max_points: 0,
    hn_total_comments: 0,
    hn_top_url: 'https://news.ycombinator.com/item?id=2',
    hn_stories: [],
    paper_count: 0,
    linked_citations: null,
    top_paper_citations: null,
    signals: {
      formal_verification: false,
      capabilities_effects: false,
      token_efficient: false,
      constrained_decoding: true,
      sandbox: false,
    },
  },
];

const SAMPLE_PAPERS = [
  {
    id: 'paper-a',
    kind: 'paper',
    title: 'Prompting Is Programming: LMQL',
    authors: ['Luca Beurer-Kellner', 'Martin Vechev'],
    year: 2023,
    submitted: '2022-12-12',
    venue: 'PLDI 2023',
    url: 'https://arxiv.org/abs/2212.06094',
    arxiv_id: '2212.06094',
    primary_category: 'cs.CL',
    theme: 'language-designs-calculi',
    tags: ['llm-native', 'constrained-decoding'],
    related: ['zerolang'],
    takeaway: 'Declarative query constraints for LLMs.',
    citations: 420,
    citations_per_year: 105.0,
    citation_source: 'openalex',
    citation_url: 'https://openalex.org/W1',
    hn_story_count: 1,
    hn_max_points: 88,
    hn_total_comments: 21,
    hn_top_url: 'https://news.ycombinator.com/item?id=10',
    hn_stories: [],
    related_project_count: 1,
    related_max_stars: 5471,
  },
  {
    id: 'paper-b',
    kind: 'paper',
    title: 'Vericoding with Contracts & Proofs',
    authors: ['Jane Doe'],
    year: 2026,
    submitted: '2026-05-01',
    venue: 'arXiv',
    url: 'https://arxiv.org/abs/2605.00001',
    arxiv_id: '2605.00001',
    primary_category: 'cs.PL',
    theme: 'formal-verification-vericoding',
    tags: ['formal-verification', 'smt'],
    related: ['vera'],
    takeaway: 'Automated proof synthesis for agent code.',
    citations: 0,
    citations_per_year: 0.0,
    citation_source: 'openalex',
    citation_url: null,
    hn_story_count: 0,
    hn_max_points: null,
    hn_total_comments: 0,
    hn_top_url: null,
    hn_stories: [],
    related_project_count: 1,
    related_max_stars: 420,
  },
  {
    id: 'essay-c',
    kind: 'essay',
    title: 'Why Agents Need New Languages',
    authors: ['Someone'],
    year: 2025,
    submitted: null,
    venue: 'Blog',
    url: 'https://example.com/essay',
    arxiv_id: null,
    primary_category: null,
    theme: 'essays-manifestos',
    tags: ['token-efficient'],
    related: [],
    takeaway: 'Manifesto on token-minimal syntax.',
    citations: null,
    citations_per_year: null,
    citation_source: null,
    citation_url: null,
    hn_story_count: 2,
    hn_max_points: 310,
    hn_total_comments: 145,
    hn_top_url: 'https://news.ycombinator.com/item?id=11',
    hn_stories: [],
    related_project_count: 0,
    related_max_stars: null,
  },
];

/* -------------------------------------------------------------------------- */
/* 1. Formatting Tests                                                        */
/* -------------------------------------------------------------------------- */

test('formatting helpers handle numbers, nulls, zeros, and dates accurately', () => {
  assert.equal(formatNumber(null), '-');
  assert.equal(formatNumber(undefined), '-');
  assert.equal(formatNumber(0), '0');
  assert.equal(formatNumber(5471), '5,471');

  assert.equal(formatCompactNumber(null), '-');
  assert.equal(formatCompactNumber(0), '0');
  assert.equal(formatCompactNumber(5471), '5,471');
  assert.equal(formatCompactNumber(26140), '26.1k');
  assert.equal(formatCompactNumber(1250000), '1.3M');

  assert.equal(formatPercent(null), '-');
  assert.equal(formatPercent(0.0642), '6.4%');

  assert.equal(formatRate(null), '-');
  assert.equal(formatRate(0), '0.0');
  assert.equal(formatRate(12.34), '12.3');
  assert.equal(formatRate(105.4), '105');

  assert.equal(formatRelativeDays(null), '-');
  assert.equal(formatRelativeDays(0), 'today');
  assert.equal(formatRelativeDays(1), '1d ago');
  assert.equal(formatRelativeDays(12), '12d ago');
  assert.equal(formatRelativeDays(75), '2mo ago');
  assert.equal(formatRelativeDays(400), '1.1y ago');

  assert.equal(formatDateShort('2026-09-16T20:39:31Z'), '2026-09-16');
  assert.equal(formatDateShort(null), '-');

  assert.equal(formatDelta(null), '');
  assert.equal(formatDelta(0), '');
  assert.equal(formatDelta(42), '+42');
  assert.equal(formatDelta(-15), '-15');

  assert.equal(escapeHtml('<script>"&\'</script>'), '&lt;script&gt;&quot;&amp;&#39;&lt;/script&gt;');
});

/* -------------------------------------------------------------------------- */
/* 2. Project Filtering & Null-Last Sorting                                   */
/* -------------------------------------------------------------------------- */

test('filterProjects supports tier, facets, presets, tags, minStars, and multi-token search', () => {
  assert.equal(filterProjects(SAMPLE_PROJECTS, createDefaultProjectState()).length, 3);

  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), tier: 'featured' }).map((p) => p.id),
    ['zerolang', 'vera']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), tier: 'watchlist' }).map((p) => p.id),
    ['legacy-aop']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), category: 'formally-verifiable' }).map((p) => p.id),
    ['vera']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), activity: 'active-30d' }).map((p) => p.id),
    ['zerolang']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), year: '<=2023' }).map((p) => p.id),
    ['legacy-aop']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), minStars: 500 }).map((p) => p.id),
    ['zerolang']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), presets: ['formal_verification', 'sandbox'] }).map((p) => p.id),
    ['vera']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), presets: ['has_hn', 'year_2026'] }).map((p) => p.id),
    ['zerolang']
  );
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), tags: ['ast-first', 'capabilities'] }).map((p) => p.id),
    ['zerolang']
  );
  // Multi-token search across name, notes, summary
  assert.deepEqual(
    filterProjects(SAMPLE_PROJECTS, { ...createDefaultProjectState(), q: 'vercel structural 2026' }).map((p) => p.id),
    ['zerolang']
  );
});

test('sortProjects always puts null values last in both asc and desc order', () => {
  const starsDesc = sortProjects(SAMPLE_PROJECTS, 'stars', 'desc').map((p) => p.id);
  const starsAsc = sortProjects(SAMPLE_PROJECTS, 'stars', 'asc').map((p) => p.id);
  assert.deepEqual(starsDesc, ['zerolang', 'vera', 'legacy-aop']);
  assert.deepEqual(starsAsc, ['vera', 'zerolang', 'legacy-aop']);

  const citesDesc = sortProjects(SAMPLE_PROJECTS, 'citations', 'desc').map((p) => p.id);
  const citesAsc = sortProjects(SAMPLE_PROJECTS, 'citations', 'asc').map((p) => p.id);
  assert.deepEqual(citesDesc, ['zerolang', 'vera', 'legacy-aop']);
  assert.deepEqual(citesAsc, ['vera', 'zerolang', 'legacy-aop']);

  // Activity: pushed_at desc = newest first; null pushed_at always last
  const actDesc = sortProjects(SAMPLE_PROJECTS, 'activity', 'desc').map((p) => p.id);
  const actAsc = sortProjects(SAMPLE_PROJECTS, 'activity', 'asc').map((p) => p.id);
  assert.deepEqual(actDesc, ['zerolang', 'vera', 'legacy-aop']);
  assert.deepEqual(actAsc, ['vera', 'zerolang', 'legacy-aop']);

  // HN: zerolang (616), legacy-aop (story_count=1, points=0), vera (null)
  const hnDesc = sortProjects(SAMPLE_PROJECTS, 'hn', 'desc').map((p) => p.id);
  const hnAsc = sortProjects(SAMPLE_PROJECTS, 'hn', 'asc').map((p) => p.id);
  assert.deepEqual(hnDesc, ['zerolang', 'legacy-aop', 'vera']);
  assert.deepEqual(hnAsc, ['legacy-aop', 'zerolang', 'vera']);
});

/* -------------------------------------------------------------------------- */
/* 3. Paper Filtering & Null-Last Sorting                                     */
/* -------------------------------------------------------------------------- */

test('filterPapers and sortPapers handle kind, arXiv, minCitations, hasProject, and null-last sorting', () => {
  assert.deepEqual(
    filterPapers(SAMPLE_PAPERS, { ...createDefaultPaperState(), kind: 'essay' }).map((w) => w.id),
    ['essay-c']
  );
  assert.deepEqual(
    filterPapers(SAMPLE_PAPERS, { ...createDefaultPaperState(), kind: 'arxiv' }).map((w) => w.id),
    ['paper-a', 'paper-b']
  );
  assert.deepEqual(
    filterPapers(SAMPLE_PAPERS, { ...createDefaultPaperState(), minCitations: 100 }).map((w) => w.id),
    ['paper-a']
  );
  assert.deepEqual(
    filterPapers(SAMPLE_PAPERS, { ...createDefaultPaperState(), hasProject: true }).map((w) => w.id),
    ['paper-a', 'paper-b']
  );
  assert.deepEqual(
    filterPapers(SAMPLE_PAPERS, { ...createDefaultPaperState(), q: 'vechev 2212.06094' }).map((w) => w.id),
    ['paper-a']
  );

  // Citations sort: paper-a (420), paper-b (0), essay-c (null ALWAYS last)
  assert.deepEqual(
    sortPapers(SAMPLE_PAPERS, 'citations', 'desc').map((w) => w.id),
    ['paper-a', 'paper-b', 'essay-c']
  );
  assert.deepEqual(
    sortPapers(SAMPLE_PAPERS, 'citations', 'asc').map((w) => w.id),
    ['paper-b', 'paper-a', 'essay-c']
  );
});

/* -------------------------------------------------------------------------- */
/* 4. Pagination, CSV/JSON Export & URL State Round-Trip                      */
/* -------------------------------------------------------------------------- */

test('paginate handles normal pages, clamping, empty lists, and pageSize=0 (All)', () => {
  const arr = Array.from({ length: 125 }, (_, i) => i + 1);
  const p1 = paginate(arr, 1, 50);
  assert.equal(p1.items.length, 50);
  assert.equal(p1.totalPages, 3);
  assert.equal(p1.start, 1);
  assert.equal(p1.end, 50);

  const clamped = paginate(arr, 99, 50);
  assert.equal(clamped.page, 3);
  assert.equal(clamped.items.length, 25);

  const all = paginate(arr, 2, 0);
  assert.equal(all.items.length, 125);
  assert.equal(all.page, 1);

  const empty = paginate([], 1, 50);
  assert.equal(empty.total, 0);
  assert.equal(empty.start, 0);
});

test('CSV escaping and exports produce valid RFC-4180 CSV and JSON', () => {
  assert.equal(escapeCsvCell(null), '');
  assert.equal(escapeCsvCell('plain'), 'plain');
  assert.equal(escapeCsvCell('a, "b"\nc'), '"a, ""b""\nc"');
  assert.equal(escapeCsvCell(['x', 'y']), 'x; y');

  const csv = projectsToCsv(SAMPLE_PROJECTS);
  const lines = csv.split('\r\n');
  assert.equal(lines.length, 4);
  assert.ok(lines[0].startsWith('id,name,tier,category'));
  assert.ok(lines[1].includes('"Graph-native language with structural patches, ""quoted"" notes."'));

  const pCsv = papersToCsv(SAMPLE_PAPERS);
  assert.equal(pCsv.split('\r\n').length, 4);

  const parsedJson = JSON.parse(toJsonExport(SAMPLE_PROJECTS));
  assert.equal(parsedJson.length, 3);
});

test('URL query serialization round-trips full explorer state cleanly', () => {
  assert.equal(serializeStateToQuery(createDefaultState()), '');

  const complex = {
    tab: 'papers',
    analyticsScope: 'featured',
    projects: {
      ...createDefaultProjectState(),
      tier: 'featured',
      q: 'lean smt',
      presets: ['formal_verification', 'has_papers'],
      category: 'formally-verifiable',
      classification: 'built-for-agents',
      activity: 'active-30d',
      status: 'active',
      year: '2026',
      minStars: 50,
      license: 'MIT',
      tags: ['smt', 'lean'],
      sortBy: 'hn',
      sortDir: 'asc',
      page: 2,
      pageSize: 50,
    },
    papers: {
      ...createDefaultPaperState(),
      kind: 'arxiv',
      q: 'constrained',
      theme: 'constrained-type-directed-decoding',
      year: '2025',
      arxivCat: 'cs.PL',
      minCitations: 10,
      hasProject: true,
      tags: ['grammar'],
      sortBy: 'citations_per_year',
      sortDir: 'asc',
      page: 3,
      pageSize: 0,
    },
    drawer: { type: 'paper', id: 'paper-a' },
  };

  const qs = serializeStateToQuery(complex);
  const restored = parseQueryToState(`?${qs}`);
  assert.deepEqual(restored, complex);

  // Invalid params degrade safely to defaults
  const safe = parseQueryToState('?tab=bogus&tier=nope&sort=invalid&stars=-5&page=abc&presets=bad');
  assert.deepEqual(safe, createDefaultState());
});

/* -------------------------------------------------------------------------- */
/* 5. Chart SVG Rendering (Synthetic & Edge Cases)                            */
/* -------------------------------------------------------------------------- */

test('SVG chart renderers produce valid SVG markup on synthetic and empty data', () => {
  const analytics = computeAnalyticsData(
    {
      projects: SAMPLE_PROJECTS,
      papers: SAMPLE_PAPERS,
      taxonomy: {
        categories: [
          { id: 'token-efficient-ai-first', label: 'Token-Efficient & AI-First', short: 'Token-Efficient', group: 'core' },
          { id: 'formally-verifiable', label: 'Formally Verifiable', short: 'Verifiable', group: 'core' },
          { id: 'classical-aop', label: 'Classical AOP', short: 'Classical AOP', group: 'secondary' },
        ],
      },
    },
    'all'
  );

  const svgs = [
    renderCategoryStackedBar(analytics.byCategory),
    renderYearTimelineBar(analytics.byYear),
    renderActivityDistribution(analytics.byActivity),
    renderHorizontalRankingChart(analytics.topStars, { action: 'open-project', unit: 'stars' }),
    renderHorizontalRankingChart(analytics.topHn, { action: 'open-project', unit: 'HN pts' }),
    renderHorizontalRankingChart(analytics.topCitedPapers, { action: 'open-paper', unit: 'citations' }),
    renderHorizontalRankingChart(analytics.topTags, { action: 'filter-tag', unit: 'projects' }),
  ];

  for (const svg of svgs) {
    assert.ok(svg.startsWith('<svg '), 'Chart must start with <svg');
    assert.ok(svg.endsWith('</svg>'), 'Chart must end with </svg>');
    assert.ok(!svg.includes('NaN'), 'Chart must never contain NaN');
    assert.ok(!svg.includes('undefined'), 'Chart must never contain undefined');
  }

  // Empty edge cases render clean empty SVG
  assert.ok(renderCategoryStackedBar([]).includes('chart-empty'));
  assert.ok(renderYearTimelineBar([]).includes('chart-empty'));
  assert.ok(renderActivityDistribution([]).includes('chart-empty'));
  assert.ok(renderHorizontalRankingChart([]).includes('chart-empty'));

  // Sparkline: >=2 points returns SVG, <2 returns empty string
  const spark = renderStarSparkline(SAMPLE_PROJECTS[0].star_history);
  assert.ok(spark.startsWith('<svg ') && spark.endsWith('</svg>') && !spark.includes('NaN'));
  assert.equal(renderStarSparkline(SAMPLE_PROJECTS[1].star_history), '');
  assert.equal(renderStarSparkline([]), '');
  assert.equal(renderStarSparkline(null), '');
});

/* -------------------------------------------------------------------------- */
/* 6. Real Dataset Integration Test (site/data/explorer.json)                 */
/* -------------------------------------------------------------------------- */

test('real site/data/explorer.json parses, filters, sorts, exports, and renders all 7 charts cleanly', (t) => {
  if (!fs.existsSync(REAL_EXPLORER_PATH)) {
    t.skip('site/data/explorer.json not generated yet');
    return;
  }

  const data = JSON.parse(fs.readFileSync(REAL_EXPLORER_PATH, 'utf8'));
  assert.equal(data.projects.length, 471, 'Expected 471 projects');
  assert.equal(data.papers.length, 446, 'Expected 446 papers/essays');

  const featured = filterProjects(data.projects, { ...createDefaultProjectState(), tier: 'featured' });
  const watchlist = filterProjects(data.projects, { ...createDefaultProjectState(), tier: 'watchlist' });
  assert.equal(featured.length, 168);
  assert.equal(watchlist.length, 303);

  // Exercise every preset filter
  for (const preset of PROJECT_PRESETS) {
    const matched = filterProjects(data.projects, {
      ...createDefaultProjectState(),
      presets: [preset.id],
    });
    assert.ok(matched.length > 0, `Preset ${preset.id} should match at least one project`);
  }

  // Exercise every sort column in both directions (no throws, lengths preserved)
  for (const col of VALID_PROJECT_SORTS) {
    assert.equal(sortProjects(data.projects, col, 'desc').length, 471);
    assert.equal(sortProjects(data.projects, col, 'asc').length, 471);
  }
  for (const col of VALID_PAPER_SORTS) {
    assert.equal(sortPapers(data.papers, col, 'desc').length, 446);
    assert.equal(sortPapers(data.papers, col, 'asc').length, 446);
  }

  // Export CSV & JSON on full dataset
  const projCsv = projectsToCsv(data.projects);
  assert.ok(projCsv.split('\r\n').length >= 472);
  const papCsv = papersToCsv(data.papers);
  assert.ok(papCsv.split('\r\n').length >= 447);

  // Analytics & all 7 SVG charts in both 'all' and 'featured' scopes
  for (const scope of ['all', 'featured']) {
    const a = computeAnalyticsData(data, scope);
    assert.ok(a.byCategory.length > 0);
    assert.ok(a.topStars.length > 0);
    assert.ok(a.topHn.length > 0);
    assert.ok(a.topCitedPapers.length > 0);
    assert.ok(a.topTags.length > 0);

    const svgs = [
      renderCategoryStackedBar(a.byCategory, { scope }),
      renderYearTimelineBar(a.byYear, { scope }),
      renderActivityDistribution(a.byActivity),
      renderHorizontalRankingChart(a.topStars, { action: 'open-project', unit: 'stars' }),
      renderHorizontalRankingChart(a.topHn, { action: 'open-project', unit: 'HN pts' }),
      renderHorizontalRankingChart(a.topCitedPapers, { action: 'open-paper', unit: 'citations' }),
      renderHorizontalRankingChart(a.topTags, { action: 'filter-tag', unit: 'projects' }),
    ];

    for (const svg of svgs) {
      assert.ok(svg.startsWith('<svg ') && svg.endsWith('</svg>'));
      assert.ok(!svg.includes('NaN'), `NaN found in SVG for scope=${scope}`);
      assert.ok(!svg.includes('undefined'), `undefined found in SVG for scope=${scope}`);
    }
  }
});
