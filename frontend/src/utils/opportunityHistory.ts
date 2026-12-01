const HISTORY_KEY = "nexora_recent_opportunities";
const COMPARISON_KEY = "nexora_compare_opportunities";
const MAX_HISTORY = 10;
const MAX_COMPARE = 3;

function readIds(key: string, max: number): number[] {
  try {
    const parsed: unknown = JSON.parse(localStorage.getItem(key) ?? "[]");
    if (!Array.isArray(parsed)) return [];
    return [...new Set(parsed.filter((id): id is number => Number.isSafeInteger(id) && id > 0))].slice(0, max);
  } catch {
    return [];
  }
}

function writeIds(key: string, ids: number[]) {
  try { localStorage.setItem(key, JSON.stringify(ids)); } catch { /* storage may be unavailable */ }
}

export interface RecentOpportunity { id: number; viewedAt: number }

export function readRecentlyViewed(): RecentOpportunity[] {
  try {
    const parsed: unknown = JSON.parse(localStorage.getItem(HISTORY_KEY) ?? "[]");
    if (!Array.isArray(parsed)) return [];
    return parsed.filter((item): item is RecentOpportunity => !!item && Number.isSafeInteger(item.id) && item.id > 0 && Number.isFinite(item.viewedAt))
      .sort((a, b) => b.viewedAt - a.viewedAt).slice(0, MAX_HISTORY);
  } catch { return []; }
}

export function recordOpportunityView(id: number) {
  if (!Number.isSafeInteger(id) || id <= 0) return;
  const items = readRecentlyViewed().filter((item) => item.id !== id);
  items.unshift({ id, viewedAt: Date.now() });
  try { localStorage.setItem(HISTORY_KEY, JSON.stringify(items.slice(0, MAX_HISTORY))); } catch { /* storage may be unavailable */ }
}

export function clearRecentlyViewed() {
  try { localStorage.removeItem(HISTORY_KEY); } catch { /* storage may be unavailable */ }
}

export function readComparisonIds() { return readIds(COMPARISON_KEY, MAX_COMPARE); }
export function toggleComparisonId(id: number): { ids: number[]; limitReached: boolean } {
  const current = readComparisonIds();
  if (current.includes(id)) {
    const ids = current.filter((item) => item !== id);
    writeIds(COMPARISON_KEY, ids);
    return { ids, limitReached: false };
  }
  if (current.length >= MAX_COMPARE) return { ids: current, limitReached: true };
  const ids = [...current, id];
  writeIds(COMPARISON_KEY, ids);
  return { ids, limitReached: false };
}
export function removeComparisonId(id: number) {
  const ids = readComparisonIds().filter((item) => item !== id);
  writeIds(COMPARISON_KEY, ids);
  return ids;
}
export function clearComparison() { writeIds(COMPARISON_KEY, []); }
