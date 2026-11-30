/**
 * Pure data logic for the Awesome Agentic Programming Languages explorer.
 * Zero DOM dependencies - shared by site/app.js and tested directly under Node.
 */

export const PROJECT_PRESETS = Object.freeze([
  { id: 'formal_verification', label: 'Formally Verified', signal: 'formal_verification' },
  { id: 'capabilities_effects', label: 'Capabilities & Effects', signal: 'capabilities_effects' },
  { id: 'token_efficient', label: 'Token-Efficient', signal: 'token_efficient' },
  { id: 'constrained_decoding', label: 'Constrained Decoding', signal: 'constrained_decoding' },
  { id: 'sandbox', label: 'Sandboxed / Code Mode', signal: 'sandbox' },
  { id: 'has_papers', label: 'Has Papers' },
  { id: 'has_hn', label: 'Discussed on HN' },
  { id: 'year_2026', label: '2026 Launches' },
]);

export const ACTIVITY_BANDS = Object.freeze([
  { id: 'active-30d', label: 'Active ≤30d', shortLabel: '≤30d', rank: 0 },
  { id: 'active-90d', label: 'Active 31–90d', shortLabel: '31–90d', rank: 1 },
  { id: 'active-1y', label: 'Active 91–365d', shortLabel: '91–365d', rank: 2 },
  { id: 'stale', label: 'Stale >1y', shortLabel: '>1y', rank: 3 },
  { id: 'archived', label: 'Archived', shortLabel: 'Archived', rank: 4 },
  { id: 'no-repo', label: 'No Repo', shortLabel: 'No Repo', rank: 5 },
]);

export const PROJECT_STATUSES = Object.freeze([
  { id: 'active', label: 'Active' },
  { id: 'production', label: 'Production' },
  { id: 'alpha', label: 'Alpha' },
  { id: 'experimental', label: 'Experimental' },
  { id: 'research', label: 'Research' },
  { id: 'archived', label: 'Archived' },
  { id: 'superseded', label: 'Superseded' },
]);

export const PROJECT_YEARS = Object.freeze([
  { id: '2026', label: '2026' },
  { id: '2025', label: '2025' },
  { id: '2024', label: '2024' },
  { id: '<=2023', label: '≤2023' },
]);

export const PAPER_YEARS = Object.freeze([
  { id: '2026', label: '2026' },
  { id: '2025', label: '2025' },
  { id: '2024', label: '2024' },
  { id: '2023', label: '2023' },
  { id: '<=2022', label: '≤2022' },
]);

export const MIN_STARS_OPTIONS = Object.freeze([0, 10, 50, 200, 1000]);
export const MIN_CITATIONS_OPTIONS = Object.freeze([0, 10, 50, 200]);

export const VALID_TABS = Object.freeze(['projects', 'papers', 'analytics']);
export const VALID_TIERS = Object.freeze(['all', 'featured', 'watchlist']);
export const VALID_PAPER_KINDS = Object.freeze(['all', 'paper', 'essay', 'arxiv']);
export const VALID_SORT_DIRS = Object.freeze(['asc', 'desc']);
export const VALID_PAGE_SIZES = Object.freeze([50, 100, 0]);

export const VALID_PROJECT_SORTS = Object.freeze([
  'name',
  'category',
  'year',
  'stars',
  'forks',
  'fork_star_ratio',
  'activity',
  'hn',
  'papers',
  'citations',
  'license',
]);

export const VALID_PAPER_SORTS = Object.freeze([
  'title',
  'date',
  'citations',
  'citations_per_year',
  'hn',
  'theme',
  'projects',
]);

export function createDefaultProjectState() {
  return {
    tier: 'all',
    q: '',
    presets: [],
    category: '',
    classification: '',
    activity: '',
    status: '',
    year: '',
    minStars: 0,
    license: '',
    tags: [],
    sortBy: 'stars',
    sortDir: 'desc',
    page: 1,
    pageSize: 100,
  };
}

export function createDefaultPaperState() {
  return {
    kind: 'all',
    q: '',
    theme: '',
    year: '',
    arxivCat: '',
    minCitations: 0,
    hasProject: false,
    tags: [],
    sortBy: 'citations',
    sortDir: 'desc',
    page: 1,
    pageSize: 100,
  };
}

export function createDefaultState() {
  return {
    tab: 'projects',
    analyticsScope: 'all',
    projects: createDefaultProjectState(),
    papers: createDefaultPaperState(),
    drawer: null,
  };
}

/* -------------------------------------------------------------------------- */
/* Formatting & escaping                                                      */
/* -------------------------------------------------------------------------- */

export function escapeHtml(value) {
  if (value === null || value === undefined) return '';
  return String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

export function formatNumber(n) {
  if (n === null || n === undefined || Number.isNaN(Number(n))) return '-';
  return Number(n).toLocaleString('en-US');
}

export function formatCompactNumber(n) {
  if (n === null || n === undefined || Number.isNaN(Number(n))) return '-';
  const num = Number(n);
  const abs = Math.abs(num);
  if (abs >= 1_000_000) {
    return `${(num / 1_000_000).toFixed(1).replace(/\.0$/, '')}M`;
  }
  if (abs >= 10_000) {
    return `${(num / 1_000).toFixed(1).replace(/\.0$/, '')}k`;
  }
  return num.toLocaleString('en-US');
}

export function formatPercent(ratio) {
  if (ratio === null || ratio === undefined || Number.isNaN(Number(ratio))) return '-';
  return `${(Number(ratio) * 100).toFixed(1)}%`;
}

export function formatRate(val) {
  if (val === null || val === undefined || Number.isNaN(Number(val))) return '-';
  const num = Number(val);
  if (num >= 100) return Math.round(num).toLocaleString('en-US');
  return num.toFixed(1);
}

export function formatRelativeDays(days) {
  if (days === null || days === undefined || Number.isNaN(Number(days))) return '-';
  const d = Math.max(0, Math.round(Number(days)));
  if (d === 0) return 'today';
  if (d === 1) return '1d ago';
  if (d < 30) return `${d}d ago`;
  if (d < 365) {
    const months = Math.max(1, Math.floor(d / 30));
    return `${months}mo ago`;
  }
  const years = (d / 365).toFixed(1).replace(/\.0$/, '');
  return `${years}y ago`;
}

export function formatDateShort(iso) {
  if (!iso || typeof iso !== 'string') return '-';
  const match = iso.match(/^\d{4}-\d{2}-\d{2}/);
  return match ? match[0] : iso.slice(0, 10);
}

export function formatDelta(delta) {
  if (delta === null || delta === undefined || Number.isNaN(Number(delta)) || Number(delta) === 0) {
    return '';
  }
  const num = Number(delta);
  const sign = num > 0 ? '+' : '-';
  return `${sign}${formatCompactNumber(Math.abs(num))}`;
}

export function getActivityMeta(band) {
  return ACTIVITY_BANDS.find((b) => b.id === band) || ACTIVITY_BANDS[ACTIVITY_BANDS.length - 1];
}

/* -------------------------------------------------------------------------- */
/* Search & filtering                                                         */
/* -------------------------------------------------------------------------- */

export function tokenizeQuery(query) {
  if (!query || typeof query !== 'string') return [];
  return query
    .trim()
    .toLowerCase()
    .split(/\s+/)
    .filter(Boolean);
}

export function matchesSearch(fields, tokens) {
  if (!tokens || tokens.length === 0) return true;
  const combined = fields
    .filter((f) => f !== null && f !== undefined && f !== '')
    .join(' ')
    .toLowerCase();
  for (let i = 0; i < tokens.length; i += 1) {
    if (!combined.includes(tokens[i])) return false;
  }
  return true;
}

export function matchesProjectPreset(project, presetId) {
  switch (presetId) {
    case 'formal_verification':
      return Boolean(project.signals && project.signals.formal_verification);
    case 'capabilities_effects':
      return Boolean(project.signals && project.signals.capabilities_effects);
    case 'token_efficient':
      return Boolean(project.signals && project.signals.token_efficient);
    case 'constrained_decoding':
      return Boolean(project.signals && project.signals.constrained_decoding);
    case 'sandbox':
      return Boolean(project.signals && project.signals.sandbox);
    case 'has_papers':
      return (project.paper_count || 0) > 0;
    case 'has_hn':
      return (project.hn_story_count || 0) > 0;
    case 'year_2026':
      return project.year === 2026;
    default:
      return true;
  }
}

export function filterProjects(projects, state) {
  if (!Array.isArray(projects)) return [];
  const s = state || createDefaultProjectState();
  const tokens = tokenizeQuery(s.q);
  const requiredTags = Array.isArray(s.tags) ? s.tags : [];
  const activePresets = Array.isArray(s.presets) ? s.presets : [];
  const minStars = Number(s.minStars) || 0;

  return projects.filter((p) => {
    if (s.tier && s.tier !== 'all' && p.tier !== s.tier) return false;
    if (s.category && p.category !== s.category) return false;
    if (s.classification && p.classification !== s.classification) return false;
    if (s.activity && p.activity_band !== s.activity) return false;
    if (s.status && p.status !== s.status) return false;

    if (s.year) {
      if (s.year === '<=2023') {
        if (p.year === null || p.year === undefined || p.year > 2023) return false;
      } else if (p.year !== Number(s.year)) {
        return false;
      }
    }

    if (minStars > 0) {
      if (p.stars === null || p.stars === undefined || p.stars < minStars) return false;
    }

    if (s.license) {
      if (p.license !== s.license) return false;
    }

    if (activePresets.length > 0) {
      for (let i = 0; i < activePresets.length; i += 1) {
        if (!matchesProjectPreset(p, activePresets[i])) return false;
      }
    }

    if (requiredTags.length > 0) {
      const pTags = Array.isArray(p.tags) ? p.tags : [];
      for (let i = 0; i < requiredTags.length; i += 1) {
        if (!pTags.includes(requiredTags[i])) return false;
      }
    }

    if (tokens.length > 0) {
      const ok = matchesSearch(
        [
          p.name,
          p.id,
          p.org_or_author,
          p.summary,
          p.repo,
          p.notes,
          p.category,
          p.license,
          Array.isArray(p.tags) ? p.tags.join(' ') : '',
        ],
        tokens
      );
      if (!ok) return false;
    }

    return true;
  });
}

export function filterPapers(papers, state) {
  if (!Array.isArray(papers)) return [];
  const s = state || createDefaultPaperState();
  const tokens = tokenizeQuery(s.q);
  const requiredTags = Array.isArray(s.tags) ? s.tags : [];
  const minCitations = Number(s.minCitations) || 0;

  return papers.filter((w) => {
    if (s.kind === 'paper' && w.kind !== 'paper') return false;
    if (s.kind === 'essay' && w.kind !== 'essay') return false;
    if (s.kind === 'arxiv' && !w.arxiv_id) return false;

    if (s.theme && w.theme !== s.theme) return false;

    if (s.year) {
      if (s.year === '<=2022') {
        if (w.year === null || w.year === undefined || w.year > 2022) return false;
      } else if (w.year !== Number(s.year)) {
        return false;
      }
    }

    if (s.arxivCat && w.primary_category !== s.arxivCat) return false;

    if (minCitations > 0) {
      if (w.citations === null || w.citations === undefined || w.citations < minCitations) {
        return false;
      }
    }

    if (s.hasProject) {
      const count =
        w.related_project_count !== null && w.related_project_count !== undefined
          ? w.related_project_count
          : Array.isArray(w.related)
            ? w.related.length
            : 0;
      if (count <= 0) return false;
    }

    if (requiredTags.length > 0) {
      const wTags = Array.isArray(w.tags) ? w.tags : [];
      for (let i = 0; i < requiredTags.length; i += 1) {
        if (!wTags.includes(requiredTags[i])) return false;
      }
    }

    if (tokens.length > 0) {
      const ok = matchesSearch(
        [
          w.title,
          w.id,
          Array.isArray(w.authors) ? w.authors.join(' ') : '',
          w.venue,
          w.arxiv_id,
          w.primary_category,
          w.takeaway,
          w.theme,
          Array.isArray(w.tags) ? w.tags.join(' ') : '',
          Array.isArray(w.related) ? w.related.join(' ') : '',
        ],
        tokens
      );
      if (!ok) return false;
    }

    return true;
  });
}

/* -------------------------------------------------------------------------- */
/* Sorting (nulls ALWAYS sort last in both asc and desc)                      */
/* -------------------------------------------------------------------------- */

function isNullish(v) {
  return v === null || v === undefined || (typeof v === 'number' && Number.isNaN(v)) || v === '';
}

export function compareNullable(a, b, dir = 'desc', comparator = null) {
  const aNull = isNullish(a);
  const bNull = isNullish(b);
  if (aNull && bNull) return 0;
  if (aNull) return 1;
  if (bNull) return -1;

  let diff;
  if (comparator) {
    diff = comparator(a, b);
  } else if (typeof a === 'string' && typeof b === 'string') {
    diff = a.localeCompare(b, 'en', { sensitivity: 'base' });
  } else {
    diff = a < b ? -1 : a > b ? 1 : 0;
  }
  return dir === 'asc' ? diff : -diff;
}

function getProjectActivitySortValue(p) {
  if (p.pushed_at) {
    const ms = Date.parse(p.pushed_at);
    if (!Number.isNaN(ms)) return ms;
  }
  if (p.days_since_push !== null && p.days_since_push !== undefined) {
    return -Number(p.days_since_push);
  }
  return null;
}

function getProjectSortValue(p, sortBy) {
  switch (sortBy) {
    case 'name':
      return p.name || null;
    case 'category':
      return p.category || null;
    case 'year':
      return p.year ?? null;
    case 'stars':
      return p.stars ?? null;
    case 'forks':
      return p.forks ?? null;
    case 'fork_star_ratio':
      return p.fork_star_ratio ?? null;
    case 'activity':
      return getProjectActivitySortValue(p);
    case 'hn':
      return p.hn_story_count > 0 && p.hn_max_points !== null && p.hn_max_points !== undefined
        ? p.hn_max_points
        : null;
    case 'papers':
      return p.paper_count > 0 ? p.paper_count : null;
    case 'citations':
      return p.linked_citations ?? null;
    case 'license':
      return p.license && p.license !== 'Unspecified' ? p.license : null;
    default:
      return p.stars ?? null;
  }
}

export function sortProjects(projects, sortBy = 'stars', sortDir = 'desc') {
  if (!Array.isArray(projects)) return [];
  const col = VALID_PROJECT_SORTS.includes(sortBy) ? sortBy : 'stars';
  const dir = sortDir === 'asc' ? 'asc' : 'desc';

  return [...projects].sort((a, b) => {
    const primary = compareNullable(getProjectSortValue(a, col), getProjectSortValue(b, col), dir);
    if (primary !== 0) return primary;
    if (col !== 'stars') {
      const byStars = compareNullable(a.stars ?? null, b.stars ?? null, 'desc');
      if (byStars !== 0) return byStars;
    }
    return compareNullable(a.name || a.id, b.name || b.id, 'asc');
  });
}

function getPaperDateSortValue(w) {
  if (w.submitted) return w.submitted;
  if (w.year !== null && w.year !== undefined) return `${String(w.year).padStart(4, '0')}-01-01`;
  return null;
}

function getPaperSortValue(w, sortBy) {
  switch (sortBy) {
    case 'title':
      return w.title || null;
    case 'date':
      return getPaperDateSortValue(w);
    case 'citations':
      return w.citations ?? null;
    case 'citations_per_year':
      return w.citations_per_year ?? null;
    case 'hn':
      return w.hn_story_count > 0 && w.hn_max_points !== null && w.hn_max_points !== undefined
        ? w.hn_max_points
        : null;
    case 'theme':
      return w.theme || null;
    case 'projects': {
      const c =
        w.related_project_count !== null && w.related_project_count !== undefined
          ? w.related_project_count
          : Array.isArray(w.related)
            ? w.related.length
            : 0;
      return c > 0 ? c : null;
    }
    default:
      return w.citations ?? null;
  }
}

export function sortPapers(papers, sortBy = 'citations', sortDir = 'desc') {
  if (!Array.isArray(papers)) return [];
  const col = VALID_PAPER_SORTS.includes(sortBy) ? sortBy : 'citations';
  const dir = sortDir === 'asc' ? 'asc' : 'desc';

  return [...papers].sort((a, b) => {
    const primary = compareNullable(getPaperSortValue(a, col), getPaperSortValue(b, col), dir);
    if (primary !== 0) return primary;
    if (col !== 'citations') {
      const byCites = compareNullable(a.citations ?? null, b.citations ?? null, 'desc');
      if (byCites !== 0) return byCites;
    }
    if (col !== 'date') {
      const byDate = compareNullable(getPaperDateSortValue(a), getPaperDateSortValue(b), 'desc');
      if (byDate !== 0) return byDate;
    }
    return compareNullable(a.title || a.id, b.title || b.id, 'asc');
  });
}

/* -------------------------------------------------------------------------- */
/* Pagination                                                                 */
/* -------------------------------------------------------------------------- */

export function paginate(items, page = 1, pageSize = 100) {
  const total = Array.isArray(items) ? items.length : 0;
  if (total === 0) {
    return { items: [], page: 1, pageSize, total: 0, totalPages: 1, start: 0, end: 0 };
  }
  if (!pageSize || pageSize <= 0) {
    return { items, page: 1, pageSize: 0, total, totalPages: 1, start: 1, end: total };
  }
  const totalPages = Math.max(1, Math.ceil(total / pageSize));
  const safePage = Math.min(Math.max(1, Math.floor(Number(page) || 1)), totalPages);
  const startIdx = (safePage - 1) * pageSize;
  const endIdx = Math.min(startIdx + pageSize, total);
  return {
    items: items.slice(startIdx, endIdx),
    page: safePage,
    pageSize,
    total,
    totalPages,
    start: startIdx + 1,
    end: endIdx,
  };
}

/* -------------------------------------------------------------------------- */
/* Facet option extraction                                                    */
/* -------------------------------------------------------------------------- */

export function countFacet(items, getter) {
  const counts = new Map();
  for (let i = 0; i < items.length; i += 1) {
    const val = getter(items[i]);
    if (Array.isArray(val)) {
      for (let j = 0; j < val.length; j += 1) {
        const v = val[j];
        if (v) counts.set(v, (counts.get(v) || 0) + 1);
      }
    } else if (val) {
      counts.set(val, (counts.get(val) || 0) + 1);
    }
  }
  return [...counts.entries()]
    .map(([id, count]) => ({ id, count }))
    .sort((a, b) => b.count - a.count || a.id.localeCompare(b.id));
}

export function getTopLicenses(projects, limit = 15) {
  const all = countFacet(projects || [], (p) => p.license);
  return all.slice(0, limit);
}

export function getArxivCategories(papers) {
  return countFacet(papers || [], (w) => w.primary_category);
}

export function getTagCounts(items) {
  return countFacet(items || [], (item) => item.tags);
}

/* -------------------------------------------------------------------------- */
/* URL state serialization / deserialization                                  */
/* -------------------------------------------------------------------------- */

export function serializeStateToQuery(state) {
  const s = state || createDefaultState();
  const def = createDefaultState();
  const params = new URLSearchParams();

  if (s.tab && VALID_TABS.includes(s.tab) && s.tab !== def.tab) {
    params.set('tab', s.tab);
  }
  if (s.analyticsScope === 'featured') {
    params.set('scope', 'featured');
  }

  const p = s.projects || def.projects;
  if (p.tier && p.tier !== def.projects.tier) params.set('tier', p.tier);
  if (p.q && p.q.trim()) params.set('q', p.q.trim());
  if (Array.isArray(p.presets) && p.presets.length > 0) params.set('presets', p.presets.join(','));
  if (p.category) params.set('cat', p.category);
  if (p.classification) params.set('cls', p.classification);
  if (p.activity) params.set('act', p.activity);
  if (p.status) params.set('status', p.status);
  if (p.year) params.set('year', p.year);
  if (Number(p.minStars) > 0) params.set('stars', String(Number(p.minStars)));
  if (p.license) params.set('lic', p.license);
  if (Array.isArray(p.tags) && p.tags.length > 0) params.set('tags', p.tags.join(','));
  if (p.sortBy && p.sortBy !== def.projects.sortBy) params.set('sort', p.sortBy);
  if (p.sortDir && p.sortDir !== def.projects.sortDir) params.set('dir', p.sortDir);
  if (Number(p.page) > 1) params.set('page', String(Number(p.page)));
  if (p.pageSize !== def.projects.pageSize) {
    params.set('size', p.pageSize === 0 ? 'all' : String(p.pageSize));
  }

  const w = s.papers || def.papers;
  if (w.kind && w.kind !== def.papers.kind) params.set('kind', w.kind);
  if (w.q && w.q.trim()) params.set('pq', w.q.trim());
  if (w.theme) params.set('theme', w.theme);
  if (w.year) params.set('pyear', w.year);
  if (w.arxivCat) params.set('acat', w.arxivCat);
  if (Number(w.minCitations) > 0) params.set('cites', String(Number(w.minCitations)));
  if (w.hasProject) params.set('linked', '1');
  if (Array.isArray(w.tags) && w.tags.length > 0) params.set('ptags', w.tags.join(','));
  if (w.sortBy && w.sortBy !== def.papers.sortBy) params.set('psort', w.sortBy);
  if (w.sortDir && w.sortDir !== def.papers.sortDir) params.set('pdir', w.sortDir);
  if (Number(w.page) > 1) params.set('ppage', String(Number(w.page)));
  if (w.pageSize !== def.papers.pageSize) {
    params.set('psize', w.pageSize === 0 ? 'all' : String(w.pageSize));
  }

  if (s.drawer && s.drawer.id) {
    if (s.drawer.type === 'project') params.set('project', s.drawer.id);
    if (s.drawer.type === 'paper') params.set('paper', s.drawer.id);
  }

  return params.toString();
}

function parseListParam(val) {
  if (!val) return [];
  return [...new Set(val.split(',').map((x) => x.trim()).filter(Boolean))];
}

function parsePageSize(val, fallback) {
  if (!val) return fallback;
  if (val === 'all' || val === '0') return 0;
  const n = Number(val);
  return VALID_PAGE_SIZES.includes(n) ? n : fallback;
}

export function parseQueryToState(searchString) {
  const state = createDefaultState();
  if (!searchString) return state;
  const clean = searchString.startsWith('?') ? searchString.slice(1) : searchString;
  const params = new URLSearchParams(clean);

  const tab = params.get('tab');
  if (tab && VALID_TABS.includes(tab)) state.tab = tab;

  const scope = params.get('scope');
  if (scope === 'featured' || scope === 'all') state.analyticsScope = scope;

  const p = state.projects;
  const tier = params.get('tier');
  if (tier && VALID_TIERS.includes(tier)) p.tier = tier;
  if (params.get('q')) p.q = params.get('q');
  const validPresetIds = new Set(PROJECT_PRESETS.map((x) => x.id));
  p.presets = parseListParam(params.get('presets')).filter((id) => validPresetIds.has(id));
  if (params.get('cat')) p.category = params.get('cat');
  if (params.get('cls')) p.classification = params.get('cls');
  if (params.get('act')) p.activity = params.get('act');
  if (params.get('status')) p.status = params.get('status');
  if (params.get('year')) p.year = params.get('year');
  const stars = Number(params.get('stars'));
  if (!Number.isNaN(stars) && stars > 0) p.minStars = stars;
  if (params.get('lic')) p.license = params.get('lic');
  p.tags = parseListParam(params.get('tags'));
  const sort = params.get('sort');
  if (sort && VALID_PROJECT_SORTS.includes(sort)) p.sortBy = sort;
  const dir = params.get('dir');
  if (dir && VALID_SORT_DIRS.includes(dir)) p.sortDir = dir;
  const page = Number(params.get('page'));
  if (!Number.isNaN(page) && page >= 1) p.page = Math.floor(page);
  p.pageSize = parsePageSize(params.get('size'), p.pageSize);

  const w = state.papers;
  const kind = params.get('kind');
  if (kind && VALID_PAPER_KINDS.includes(kind)) w.kind = kind;
  if (params.get('pq')) w.q = params.get('pq');
  if (params.get('theme')) w.theme = params.get('theme');
  if (params.get('pyear')) w.year = params.get('pyear');
  if (params.get('acat')) w.arxivCat = params.get('acat');
  const cites = Number(params.get('cites'));
  if (!Number.isNaN(cites) && cites > 0) w.minCitations = cites;
  if (params.get('linked') === '1' || params.get('linked') === 'true') w.hasProject = true;
  w.tags = parseListParam(params.get('ptags'));
  const psort = params.get('psort');
  if (psort && VALID_PAPER_SORTS.includes(psort)) w.sortBy = psort;
  const pdir = params.get('pdir');
  if (pdir && VALID_SORT_DIRS.includes(pdir)) w.sortDir = pdir;
  const ppage = Number(params.get('ppage'));
  if (!Number.isNaN(ppage) && ppage >= 1) w.page = Math.floor(ppage);
  w.pageSize = parsePageSize(params.get('psize'), w.pageSize);

  if (params.get('project')) {
    state.drawer = { type: 'project', id: params.get('project') };
  } else if (params.get('paper')) {
    state.drawer = { type: 'paper', id: params.get('paper') };
  }

  return state;
}

/* -------------------------------------------------------------------------- */
/* CSV & JSON exports                                                         */
/* -------------------------------------------------------------------------- */

export function escapeCsvCell(value) {
  if (value === null || value === undefined) return '';
  const str = Array.isArray(value) ? value.join('; ') : String(value);
  if (/[",\r\n]/.test(str)) {
    return `"${str.replace(/"/g, '""')}"`;
  }
  return str;
}

const PROJECT_CSV_COLUMNS = [
  'id',
  'name',
  'tier',
  'category',
  'classification',
  'status',
  'year',
  'license',
  'org_or_author',
  'stars',
  'forks',
  'open_issues',
  'fork_star_ratio',
  'pushed_at',
  'days_since_push',
  'activity_band',
  'archived',
  'hn_story_count',
  'hn_max_points',
  'hn_total_comments',
  'hn_top_url',
  'paper_count',
  'linked_citations',
  'tags',
  'url',
  'homepage',
  'summary',
];

const PAPER_CSV_COLUMNS = [
  'id',
  'kind',
  'title',
  'authors',
  'year',
  'submitted',
  'venue',
  'arxiv_id',
  'primary_category',
  'theme',
  'citations',
  'citations_per_year',
  'citation_source',
  'hn_story_count',
  'hn_max_points',
  'hn_top_url',
  'related_project_count',
  'related',
  'tags',
  'url',
  'takeaway',
];

export function rowsToCsv(rows, columns) {
  const header = columns.map(escapeCsvCell).join(',');
  const lines = [header];
  for (let i = 0; i < rows.length; i += 1) {
    const row = rows[i];
    lines.push(columns.map((col) => escapeCsvCell(row[col])).join(','));
  }
  return lines.join('\r\n');
}

export function projectsToCsv(projects) {
  return rowsToCsv(projects || [], PROJECT_CSV_COLUMNS);
}

export function papersToCsv(papers) {
  return rowsToCsv(papers || [], PAPER_CSV_COLUMNS);
}

export function toJsonExport(items) {
  return JSON.stringify(items || [], null, 2);
}

/* -------------------------------------------------------------------------- */
/* Analytics aggregations                                                     */
/* -------------------------------------------------------------------------- */

export function computeAnalyticsData(explorerData, scope = 'all') {
  const allProjects = Array.isArray(explorerData?.projects) ? explorerData.projects : [];
  const allPapers = Array.isArray(explorerData?.papers) ? explorerData.papers : [];
  const categories = Array.isArray(explorerData?.taxonomy?.categories)
    ? explorerData.taxonomy.categories
    : [];

  const scopedProjects =
    scope === 'featured' ? allProjects.filter((p) => p.tier === 'featured') : allProjects;

  // 1. Projects by Category (Featured vs Watchlist stacked)
  const catMap = new Map();
  for (const c of categories) {
    catMap.set(c.id, {
      id: c.id,
      label: c.label,
      short: c.short || c.label,
      group: c.group || 'core',
      featured: 0,
      watchlist: 0,
      total: 0,
    });
  }
  for (const p of scopedProjects) {
    if (!catMap.has(p.category)) {
      catMap.set(p.category, {
        id: p.category,
        label: p.category,
        short: p.category,
        group: 'other',
        featured: 0,
        watchlist: 0,
        total: 0,
      });
    }
    const entry = catMap.get(p.category);
    if (p.tier === 'featured') entry.featured += 1;
    else entry.watchlist += 1;
    entry.total += 1;
  }
  const byCategory = [...catMap.values()]
    .filter((c) => c.total > 0)
    .sort((a, b) => b.total - a.total);

  // 2. Launch Timeline by Year
  const yearBuckets = [
    { id: '<=2021', label: '≤2021', featured: 0, watchlist: 0, total: 0 },
    { id: '2022', label: '2022', featured: 0, watchlist: 0, total: 0 },
    { id: '2023', label: '2023', featured: 0, watchlist: 0, total: 0 },
    { id: '2024', label: '2024', featured: 0, watchlist: 0, total: 0 },
    { id: '2025', label: '2025', featured: 0, watchlist: 0, total: 0 },
    { id: '2026', label: '2026', featured: 0, watchlist: 0, total: 0 },
  ];
  const yearById = new Map(yearBuckets.map((b) => [b.id, b]));
  for (const p of scopedProjects) {
    if (p.year === null || p.year === undefined) continue;
    let bucketId;
    if (p.year <= 2021) bucketId = '<=2021';
    else if (p.year >= 2026) bucketId = '2026';
    else bucketId = String(p.year);
    const bucket = yearById.get(bucketId);
    if (bucket) {
      if (p.tier === 'featured') bucket.featured += 1;
      else bucket.watchlist += 1;
      bucket.total += 1;
    }
  }

  // 3. Activity Freshness
  const activityCounts = new Map(ACTIVITY_BANDS.map((b) => [b.id, 0]));
  for (const p of scopedProjects) {
    const band = activityCounts.has(p.activity_band) ? p.activity_band : 'no-repo';
    activityCounts.set(band, (activityCounts.get(band) || 0) + 1);
  }
  const denom = Math.max(1, scopedProjects.length);
  const byActivity = ACTIVITY_BANDS.map((b) => {
    const count = activityCounts.get(b.id) || 0;
    return {
      id: b.id,
      label: b.label,
      shortLabel: b.shortLabel,
      count,
      pct: count / denom,
    };
  });

  // 4. Top 15 Projects by GitHub Stars
  const topStars = scopedProjects
    .filter((p) => p.stars !== null && p.stars !== undefined && p.stars > 0)
    .sort((a, b) => b.stars - a.stars || a.name.localeCompare(b.name))
    .slice(0, 15)
    .map((p) => ({
      id: p.id,
      label: p.name,
      sublabel: p.org_or_author || p.repo || '',
      value: p.stars,
      tier: p.tier,
      category: p.category,
    }));

  // 5. Top 15 Projects by Hacker News Points
  const topHn = scopedProjects
    .filter((p) => p.hn_story_count > 0 && p.hn_max_points !== null && p.hn_max_points > 0)
    .sort((a, b) => b.hn_max_points - a.hn_max_points || a.name.localeCompare(b.name))
    .slice(0, 15)
    .map((p) => ({
      id: p.id,
      label: p.name,
      sublabel: `${p.hn_story_count} ${p.hn_story_count === 1 ? 'story' : 'stories'} · ${p.hn_total_comments || 0} comments`,
      value: p.hn_max_points,
      tier: p.tier,
    }));

  // 6. Top 15 Papers by Citation Count
  const topCitedPapers = allPapers
    .filter((w) => w.citations !== null && w.citations !== undefined && w.citations > 0)
    .sort((a, b) => b.citations - a.citations || a.title.localeCompare(b.title))
    .slice(0, 15)
    .map((w) => ({
      id: w.id,
      label: w.title,
      sublabel: [w.venue, w.year].filter(Boolean).join(' · '),
      value: w.citations,
      citationsPerYear: w.citations_per_year,
    }));

  // 7. Top 16 Design Trends & Tags
  const topTags = getTagCounts(scopedProjects)
    .slice(0, 16)
    .map((t) => ({
      id: t.id,
      label: t.id,
      value: t.count,
    }));

  return {
    scope,
    totalScopedProjects: scopedProjects.length,
    byCategory,
    byYear: yearBuckets,
    byActivity,
    topStars,
    topHn,
    topCitedPapers,
    topTags,
  };
}
