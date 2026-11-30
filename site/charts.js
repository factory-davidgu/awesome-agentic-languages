/**
 * Zero-dependency responsive inline SVG chart generators.
 * Pure ES module - safe to import in both browser and Node test suites.
 */

import {
  escapeHtml,
  formatCompactNumber,
  formatNumber,
  formatPercent,
  formatRate,
} from './data-logic.js';

function truncate(str, maxLen) {
  if (!str) return '';
  const s = String(str);
  if (s.length <= maxLen) return s;
  return `${s.slice(0, Math.max(1, maxLen - 1)).trimEnd()}…`;
}

function niceMax(rawMax) {
  if (!rawMax || rawMax <= 0) return 10;
  const magnitude = Math.pow(10, Math.floor(Math.log10(rawMax)));
  const norm = rawMax / magnitude;
  let step;
  if (norm <= 1.2) step = 1.2;
  else if (norm <= 1.5) step = 1.5;
  else if (norm <= 2) step = 2;
  else if (norm <= 2.5) step = 2.5;
  else if (norm <= 3) step = 3;
  else if (norm <= 4) step = 4;
  else if (norm <= 5) step = 5;
  else if (norm <= 6) step = 6;
  else if (norm <= 8) step = 8;
  else step = 10;
  return Math.ceil(step * magnitude);
}

export function renderEmptyChart(message = 'No data available for the current scope.', height = 180) {
  return `<svg class="chart-svg chart-empty" viewBox="0 0 600 ${height}" role="img" aria-label="${escapeHtml(message)}">
  <rect x="0.5" y="0.5" width="599" height="${height - 1}" rx="8" fill="var(--bg-subtle)" stroke="var(--border-subtle)" stroke-dasharray="4 4"/>
  <text x="300" y="${Math.round(height / 2) + 4}" text-anchor="middle" class="svg-muted" font-size="13">${escapeHtml(message)}</text>
</svg>`;
}

/**
 * 1. Projects by Category (Horizontal Stacked Bar: Featured vs Watchlist)
 */
export function renderCategoryStackedBar(items, options = {}) {
  const list = Array.isArray(items) ? items : [];
  if (list.length === 0) {
    return renderEmptyChart('No projects match this scope.');
  }

  const width = 1040;
  const topPad = 34;
  const rowH = 30;
  const barH = 16;
  const bottomPad = 24;
  const leftX = 184;
  const rightPad = 76;
  const plotW = width - leftX - rightPad;
  const height = topPad + list.length * rowH + bottomPad;

  const maxVal = niceMax(Math.max(...list.map((d) => d.total || 0), 1));
  const ticks = [0, 0.25, 0.5, 0.75, 1];
  const showWatchlist = options.scope !== 'featured';

  const parts = [];
  parts.push(
    `<svg class="chart-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="Projects by category">`
  );

  // Legend
  parts.push(`<g class="svg-legend" transform="translate(${leftX}, 14)">`);
  parts.push(`<rect x="0" y="-9" width="10" height="10" rx="2.5" fill="var(--chart-primary)"/>`);
  parts.push(`<text x="15" y="0" class="svg-legend-text">Featured</text>`);
  if (showWatchlist) {
    parts.push(`<rect x="86" y="-9" width="10" height="10" rx="2.5" fill="var(--chart-secondary)"/>`);
    parts.push(`<text x="101" y="0" class="svg-legend-text">Watchlist</text>`);
  }
  parts.push(`</g>`);

  // Gridlines
  for (const t of ticks) {
    const x = +(leftX + plotW * t).toFixed(1);
    const val = Math.round(maxVal * t);
    parts.push(
      `<line x1="${x}" y1="${topPad - 4}" x2="${x}" y2="${height - bottomPad}" stroke="var(--border-subtle)" stroke-dasharray="${t === 0 ? 'none' : '2 3'}"/>`
    );
    parts.push(
      `<text x="${x}" y="${height - 8}" text-anchor="middle" class="svg-axis">${formatCompactNumber(val)}</text>`
    );
  }

  // Rows
  list.forEach((d, idx) => {
    const y = topPad + idx * rowH;
    const barY = y + Math.round((rowH - barH) / 2);
    const featW = d.featured > 0 ? Math.max(2, (d.featured / maxVal) * plotW) : 0;
    const watchW = d.watchlist > 0 ? Math.max(2, (d.watchlist / maxVal) * plotW) : 0;
    const totalW = Math.min(plotW, featW + watchW);
    const tooltip = `${d.label}: ${formatNumber(d.total)} total (${formatNumber(d.featured)} featured, ${formatNumber(d.watchlist)} watchlist)`;

    parts.push(
      `<g class="chart-row interactive" tabindex="0" role="button" data-action="filter-category" data-value="${escapeHtml(d.id)}" data-tooltip="${escapeHtml(tooltip)}" aria-label="${escapeHtml(tooltip)}">`
    );
    parts.push(`<title>${escapeHtml(tooltip)}</title>`);
    parts.push(`<rect class="chart-hit" x="2" y="${y + 1}" width="${width - 4}" height="${rowH - 2}" rx="5" fill="transparent"/>`);
    parts.push(
      `<text x="${leftX - 10}" y="${y + Math.round(rowH / 2) + 4}" text-anchor="end" class="svg-label">${escapeHtml(truncate(d.short || d.label, 21))}</text>`
    );

    if (featW > 0) {
      parts.push(
        `<rect x="${leftX}" y="${barY}" width="${featW.toFixed(1)}" height="${barH}" rx="3" fill="var(--chart-primary)"/>`
      );
    }
    if (watchW > 0) {
      const wx = leftX + featW;
      const wClamped = Math.max(0, Math.min(watchW, leftX + plotW - wx));
      parts.push(
        `<rect x="${wx.toFixed(1)}" y="${barY}" width="${wClamped.toFixed(1)}" height="${barH}" rx="3" fill="var(--chart-secondary)"/>`
      );
    }

    parts.push(
      `<text x="${(leftX + totalW + 8).toFixed(1)}" y="${y + Math.round(rowH / 2) + 4}" class="svg-value">${formatNumber(d.total)}</text>`
    );
    parts.push(`</g>`);
  });

  parts.push(`</svg>`);
  return parts.join('\n');
}

/**
 * 2. Launch Timeline by Year (Vertical Stacked Bar Chart)
 */
export function renderYearTimelineBar(items, options = {}) {
  const list = Array.isArray(items) ? items : [];
  const maxTotal = Math.max(...list.map((d) => d.total || 0), 0);
  if (list.length === 0 || maxTotal === 0) {
    return renderEmptyChart('No launch year data available.');
  }

  const width = 600;
  const height = 276;
  const leftX = 44;
  const rightPad = 18;
  const topPad = 36;
  const bottomPad = 34;
  const plotW = width - leftX - rightPad;
  const plotH = height - topPad - bottomPad;
  const maxVal = niceMax(maxTotal);
  const showWatchlist = options.scope !== 'featured';

  const parts = [];
  parts.push(
    `<svg class="chart-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="Project launch timeline by year">`
  );

  // Legend
  parts.push(`<g class="svg-legend" transform="translate(${leftX}, 16)">`);
  parts.push(`<rect x="0" y="-9" width="10" height="10" rx="2.5" fill="var(--chart-primary)"/>`);
  parts.push(`<text x="15" y="0" class="svg-legend-text">Featured</text>`);
  if (showWatchlist) {
    parts.push(`<rect x="86" y="-9" width="10" height="10" rx="2.5" fill="var(--chart-secondary)"/>`);
    parts.push(`<text x="101" y="0" class="svg-legend-text">Watchlist</text>`);
  }
  parts.push(`</g>`);

  // Horizontal gridlines
  const ticks = [0, 0.25, 0.5, 0.75, 1];
  for (const t of ticks) {
    const y = +(topPad + plotH * (1 - t)).toFixed(1);
    const val = Math.round(maxVal * t);
    parts.push(
      `<line x1="${leftX}" y1="${y}" x2="${width - rightPad}" y2="${y}" stroke="var(--border-subtle)" stroke-dasharray="${t === 0 ? 'none' : '2 3'}"/>`
    );
    parts.push(
      `<text x="${leftX - 8}" y="${y + 4}" text-anchor="end" class="svg-axis">${formatCompactNumber(val)}</text>`
    );
  }

  const slotW = plotW / list.length;
  const barW = Math.min(54, Math.max(24, slotW * 0.56));

  list.forEach((d, idx) => {
    const cx = leftX + slotW * idx + slotW / 2;
    const x = cx - barW / 2;
    const featH = d.featured > 0 ? Math.max(2, (d.featured / maxVal) * plotH) : 0;
    const watchH = d.watchlist > 0 ? Math.max(2, (d.watchlist / maxVal) * plotH) : 0;
    const totalH = Math.min(plotH, featH + watchH);
    const baseY = topPad + plotH;
    const filterYear = d.id === '<=2021' || d.id === '2022' || d.id === '2023' ? '<=2023' : d.id;
    const tooltip = `${d.label}: ${formatNumber(d.total)} projects (${formatNumber(d.featured)} featured, ${formatNumber(d.watchlist)} watchlist)`;

    parts.push(
      `<g class="chart-row interactive" tabindex="0" role="button" data-action="filter-year" data-value="${escapeHtml(filterYear)}" data-tooltip="${escapeHtml(tooltip)}" aria-label="${escapeHtml(tooltip)}">`
    );
    parts.push(`<title>${escapeHtml(tooltip)}</title>`);
    parts.push(
      `<rect class="chart-hit" x="${(leftX + slotW * idx + 4).toFixed(1)}" y="${topPad - 8}" width="${(slotW - 8).toFixed(1)}" height="${plotH + 34}" rx="6" fill="transparent"/>`
    );

    if (featH > 0) {
      parts.push(
        `<rect x="${x.toFixed(1)}" y="${(baseY - featH).toFixed(1)}" width="${barW.toFixed(1)}" height="${featH.toFixed(1)}" rx="3" fill="var(--chart-primary)"/>`
      );
    }
    if (watchH > 0) {
      const wy = Math.max(topPad, baseY - featH - watchH);
      const wh = Math.max(0, baseY - featH - wy);
      parts.push(
        `<rect x="${x.toFixed(1)}" y="${wy.toFixed(1)}" width="${barW.toFixed(1)}" height="${wh.toFixed(1)}" rx="3" fill="var(--chart-secondary)"/>`
      );
    }

    if (d.total > 0) {
      parts.push(
        `<text x="${cx.toFixed(1)}" y="${(baseY - totalH - 6).toFixed(1)}" text-anchor="middle" class="svg-value">${formatNumber(d.total)}</text>`
      );
    }
    parts.push(
      `<text x="${cx.toFixed(1)}" y="${height - 10}" text-anchor="middle" class="svg-label">${escapeHtml(d.label)}</text>`
    );
    parts.push(`</g>`);
  });

  parts.push(`</svg>`);
  return parts.join('\n');
}

/**
 * 3. Repository Activity Freshness (Segmented ribbon + horizontal breakdown)
 */
const ACTIVITY_COLOR_VAR = {
  'active-30d': 'var(--activity-30d)',
  'active-90d': 'var(--activity-90d)',
  'active-1y': 'var(--activity-1y)',
  stale: 'var(--activity-stale)',
  archived: 'var(--activity-archived)',
  'no-repo': 'var(--activity-none)',
};

export function renderActivityDistribution(items) {
  const list = Array.isArray(items) ? items : [];
  const total = list.reduce((acc, d) => acc + (d.count || 0), 0);
  if (list.length === 0 || total === 0) {
    return renderEmptyChart('No repository activity data available.');
  }

  const width = 600;
  const ribbonX = 16;
  const ribbonW = width - 32;
  const ribbonY = 14;
  const ribbonH = 16;
  const rowStartY = 50;
  const rowH = 34;
  const leftX = 136;
  const rightPad = 104;
  const plotW = width - leftX - rightPad;
  const height = rowStartY + list.length * rowH + 10;
  const maxVal = Math.max(...list.map((d) => d.count || 0), 1);

  const parts = [];
  parts.push(
    `<svg class="chart-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="Repository activity freshness distribution">`
  );

  // Proportional stacked summary ribbon
  parts.push(`<defs><clipPath id="activity-ribbon-clip"><rect x="${ribbonX}" y="${ribbonY}" width="${ribbonW}" height="${ribbonH}" rx="8"/></clipPath></defs>`);
  parts.push(`<g clip-path="url(#activity-ribbon-clip)">`);
  let curX = ribbonX;
  for (const d of list) {
    if (!d.count) continue;
    const segW = (d.count / total) * ribbonW;
    const color = ACTIVITY_COLOR_VAR[d.id] || 'var(--chart-secondary)';
    const tooltip = `${d.label}: ${formatNumber(d.count)} projects (${formatPercent(d.pct)})`;
    parts.push(
      `<rect class="interactive" x="${curX.toFixed(2)}" y="${ribbonY}" width="${Math.max(1.5, segW).toFixed(2)}" height="${ribbonH}" fill="${color}" data-action="filter-activity" data-value="${escapeHtml(d.id)}" data-tooltip="${escapeHtml(tooltip)}"><title>${escapeHtml(tooltip)}</title></rect>`
    );
    curX += segW;
  }
  parts.push(`</g>`);

  // Horizontal bars
  list.forEach((d, idx) => {
    const y = rowStartY + idx * rowH;
    const color = ACTIVITY_COLOR_VAR[d.id] || 'var(--chart-secondary)';
    const barW = d.count > 0 ? Math.max(3, (d.count / maxVal) * plotW) : 0;
    const tooltip = `${d.label}: ${formatNumber(d.count)} projects (${formatPercent(d.pct)})`;

    parts.push(
      `<g class="chart-row interactive" tabindex="0" role="button" data-action="filter-activity" data-value="${escapeHtml(d.id)}" data-tooltip="${escapeHtml(tooltip)}" aria-label="${escapeHtml(tooltip)}">`
    );
    parts.push(`<title>${escapeHtml(tooltip)}</title>`);
    parts.push(`<rect class="chart-hit" x="4" y="${y + 2}" width="${width - 8}" height="${rowH - 4}" rx="5" fill="transparent"/>`);
    parts.push(`<circle cx="22" cy="${y + Math.round(rowH / 2)}" r="4.5" fill="${color}"/>`);
    parts.push(
      `<text x="34" y="${y + Math.round(rowH / 2) + 4}" class="svg-label">${escapeHtml(d.label)}</text>`
    );
    parts.push(
      `<rect x="${leftX}" y="${y + 10}" width="${plotW}" height="14" rx="4" fill="var(--bg-subtle)"/>`
    );
    if (barW > 0) {
      parts.push(
        `<rect x="${leftX}" y="${y + 10}" width="${barW.toFixed(1)}" height="14" rx="4" fill="${color}"/>`
      );
    }
    parts.push(
      `<text x="${width - 14}" y="${y + Math.round(rowH / 2) + 4}" text-anchor="end" class="svg-value">${formatNumber(d.count)} <tspan class="svg-muted">(${formatPercent(d.pct)})</tspan></text>`
    );
    parts.push(`</g>`);
  });

  parts.push(`</svg>`);
  return parts.join('\n');
}

/**
 * 4-7. Generic Horizontal Ranking Bar Chart (Stars, HN, Citations, Tags)
 */
export function renderHorizontalRankingChart(items, options = {}) {
  const list = Array.isArray(items) ? items : [];
  if (list.length === 0) {
    return renderEmptyChart(options.emptyMessage || 'No ranked items available.');
  }

  const width = options.width || 660;
  const labelW = options.labelWidth || 195;
  const maxChars = options.maxChars || 25;
  const rightPad = options.rightPad || 72;
  const rowH = options.rowH || 28;
  const barH = 14;
  const topPad = 10;
  const bottomPad = 10;
  const rankW = 28;
  const leftX = rankW + labelW + 10;
  const plotW = Math.max(120, width - leftX - rightPad);
  const height = topPad + list.length * rowH + bottomPad;

  const maxVal = Math.max(...list.map((d) => Number(d.value) || 0), 1);
  const fill = options.color || 'var(--chart-primary)';
  const action = options.action || '';
  const unit = options.unit || '';
  const fmt = options.valueFormatter || formatCompactNumber;

  const parts = [];
  parts.push(
    `<svg class="chart-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="${escapeHtml(options.ariaLabel || 'Ranked bar chart')}">`
  );

  list.forEach((d, idx) => {
    const y = topPad + idx * rowH;
    const barY = y + Math.round((rowH - barH) / 2);
    const val = Number(d.value) || 0;
    const barW = val > 0 ? Math.max(3, (val / maxVal) * plotW) : 0;
    const sub = d.sublabel ? ` (${d.sublabel})` : '';
    const extra =
      d.citationsPerYear !== null && d.citationsPerYear !== undefined
        ? ` · ${formatRate(d.citationsPerYear)}/yr`
        : '';
    const tooltip = `${d.label}${sub}: ${formatNumber(val)}${unit ? ` ${unit}` : ''}${extra}`;
    const rankStr = String(idx + 1).padStart(2, '0');

    parts.push(
      `<g class="chart-row ${action ? 'interactive' : ''}" ${action ? `tabindex="0" role="button" data-action="${escapeHtml(action)}" data-value="${escapeHtml(d.id)}"` : ''} data-tooltip="${escapeHtml(tooltip)}" aria-label="${escapeHtml(tooltip)}">`
    );
    parts.push(`<title>${escapeHtml(tooltip)}</title>`);
    parts.push(`<rect class="chart-hit" x="2" y="${y + 1}" width="${width - 4}" height="${rowH - 2}" rx="5" fill="transparent"/>`);
    parts.push(
      `<text x="22" y="${y + Math.round(rowH / 2) + 4}" text-anchor="end" class="svg-rank">${rankStr}</text>`
    );
    parts.push(
      `<text x="${rankW + 6}" y="${y + Math.round(rowH / 2) + 4}" class="svg-label">${escapeHtml(truncate(d.label, maxChars))}</text>`
    );
    parts.push(
      `<rect x="${leftX}" y="${barY}" width="${plotW}" height="${barH}" rx="3.5" fill="var(--bg-subtle)"/>`
    );
    if (barW > 0) {
      parts.push(
        `<rect x="${leftX}" y="${barY}" width="${barW.toFixed(1)}" height="${barH}" rx="3.5" fill="${fill}"/>`
      );
    }
    parts.push(
      `<text x="${width - 8}" y="${y + Math.round(rowH / 2) + 4}" text-anchor="end" class="svg-value">${escapeHtml(fmt(val))}</text>`
    );
    parts.push(`</g>`);
  });

  parts.push(`</svg>`);
  return parts.join('\n');
}

/**
 * Compact Star History Sparkline for the Project Detail Drawer.
 * Returns empty string if fewer than 2 valid points exist.
 */
export function renderStarSparkline(history) {
  if (!Array.isArray(history)) return '';
  const pts = history
    .filter((pt) => pt && pt.date && pt.stars !== null && pt.stars !== undefined && !Number.isNaN(Number(pt.stars)))
    .map((pt) => ({ date: String(pt.date), stars: Number(pt.stars) }));

  if (pts.length < 2) return '';

  const width = 340;
  const height = 74;
  const padX = 12;
  const topY = 12;
  const bottomY = 52;
  const plotW = width - padX * 2;
  const plotH = bottomY - topY;

  const vals = pts.map((p) => p.stars);
  const minV = Math.min(...vals);
  const maxV = Math.max(...vals);
  const span = maxV - minV;

  const coords = pts.map((p, i) => {
    const x = padX + (i / (pts.length - 1)) * plotW;
    const norm = span === 0 ? 0.5 : (p.stars - minV) / span;
    const y = bottomY - norm * plotH;
    return { x: +x.toFixed(1), y: +y.toFixed(1), ...p };
  });

  const linePath = coords.map((c, i) => `${i === 0 ? 'M' : 'L'}${c.x},${c.y}`).join(' ');
  const areaPath = `${linePath} L${coords[coords.length - 1].x},${bottomY} L${coords[0].x},${bottomY} Z`;
  const first = coords[0];
  const last = coords[coords.length - 1];
  const delta = last.stars - first.stars;
  const label = `Star history from ${first.date} (${formatNumber(first.stars)}) to ${last.date} (${formatNumber(last.stars)})`;

  return `<svg class="sparkline-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="${escapeHtml(label)}">
  <title>${escapeHtml(label)}</title>
  <defs>
    <linearGradient id="spark-grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="var(--chart-primary)" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="var(--chart-primary)" stop-opacity="0.02"/>
    </linearGradient>
  </defs>
  <path d="${areaPath}" fill="url(#spark-grad)"/>
  <path d="${linePath}" fill="none" stroke="var(--chart-primary)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="${first.x}" cy="${first.y}" r="3" fill="var(--bg-surface)" stroke="var(--chart-primary)" stroke-width="2"/>
  <circle cx="${last.x}" cy="${last.y}" r="3.5" fill="var(--chart-primary)"/>
  <text x="${padX}" y="${height - 4}" class="svg-axis">${escapeHtml(first.date)} · ${formatCompactNumber(first.stars)}</text>
  <text x="${width - padX}" y="${height - 4}" text-anchor="end" class="svg-axis">${escapeHtml(last.date)} · ${formatCompactNumber(last.stars)}${delta !== 0 ? ` (${delta > 0 ? '+' : ''}${formatCompactNumber(delta)})` : ''}</text>
</svg>`;
}
