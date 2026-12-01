import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getOpportunities } from "../api/opportunities";
import { AppShell } from "../components/AppShell";
import { getCategoryStyle } from "../utils/category";
import { formatDeadline } from "../utils/deadline";
import { clearComparison, readComparisonIds, removeComparisonId } from "../utils/opportunityHistory";
import type { Opportunity } from "../types/opportunity";

const FIELD_NAMES = ["Organization", "Category", "Description", "Required skills", "Eligibility", "Academic branch", "Semester requirements", "Deadline", "Mode"];

export function OpportunityCompare() {
  const [ids, setIds] = useState(readComparisonIds);
  const [opportunities, setOpportunities] = useState<Opportunity[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  useEffect(() => {
    let cancelled = false;
    getOpportunities().then((data) => { if (!cancelled) setOpportunities(data); }).catch((e: unknown) => { if (!cancelled) setError(e instanceof Error ? e.message : "Could not load opportunities"); }).finally(() => { if (!cancelled) setLoading(false); });
    return () => { cancelled = true; };
  }, []);
  const selected = ids.map((id) => opportunities.find((item) => item.id === id)).filter((item): item is Opportunity => !!item);
  const remove = (id: number) => setIds(removeComparisonId(id));
  const clear = () => { clearComparison(); setIds([]); };
  const valueFor = (opportunity: Opportunity, field: string): string => {
    const eligibility = opportunity.eligibility;
    switch (field) {
      case "Organization": return opportunity.organizer || "Unavailable";
      case "Category": return opportunity.category || "Unavailable";
      case "Description": return opportunity.description || "Unavailable";
      case "Required skills": return opportunity.skills?.length ? opportunity.skills.join(", ") : "Unavailable";
      case "Eligibility": return eligibility ? (eligibility.is_uncertain ? "Uncertain — verify with organizer" : "Specified") : "Unavailable";
      case "Academic branch": return eligibility?.eligible_branches.length ? eligibility.eligible_branches.join(", ") : "Unavailable";
      case "Semester requirements": return eligibility?.eligible_semesters.length ? eligibility.eligible_semesters.join(", ") : "Unavailable";
      case "Deadline": return opportunity.deadline ? formatDeadline(opportunity.deadline) : "Unavailable";
      case "Mode": return opportunity.mode || "Unavailable";
      default: return "Unavailable";
    }
  };
  return <AppShell><main className="mx-auto max-w-7xl px-4 py-8 sm:px-8 lg:px-10">
    <div className="mb-7 flex flex-wrap items-end justify-between gap-4"><div><p className="text-xs font-semibold uppercase tracking-[0.16em] text-teal-300">Decision workspace</p><h1 className="mt-2 font-display text-3xl font-semibold text-ink">Compare opportunities</h1><p className="mt-2 text-sm text-ink-muted">Compare up to three options. Details load from the current opportunity feed.</p></div>{ids.length > 0 && <button onClick={clear} className="rounded-lg border border-navy-700 px-3 py-2 text-sm text-ink-muted hover:text-ink focus-visible:outline-2 focus-visible:outline-teal-300">Clear all</button>}</div>
    {error && <p role="alert" className="mb-4 text-sm text-amber-300">{error}</p>}
    {loading ? <p className="py-12 text-center text-ink-muted">Loading current opportunity details…</p> : !selected.length ? <section className="rounded-2xl border border-dashed border-navy-700 p-12 text-center"><h2 className="font-display text-xl font-semibold text-ink">Nothing to compare yet</h2><p className="mt-2 text-sm text-ink-muted">Choose Compare on an opportunity detail card to build a side by side view.</p><Link to="/opportunities" className="mt-4 inline-block text-sm font-semibold text-teal-300">Explore opportunities →</Link></section> : <div className="overflow-x-auto rounded-2xl border border-navy-700"><div className="min-w-[760px]" style={{ display: "grid", gridTemplateColumns: `170px repeat(${selected.length}, minmax(220px, 1fr))` }}>
      <div className="bg-navy-900 p-4 text-xs font-semibold uppercase tracking-wider text-ink-muted">Opportunity</div>
      {selected.map((opp) => <div key={opp.id} className="border-l border-navy-700 bg-navy-800 p-4"><div className={`inline-flex rounded border px-2 py-1 text-[10px] uppercase ${getCategoryStyle(opp.category).chip}`}>{opp.category || "Unavailable"}</div><h2 className="mt-3 font-display font-semibold text-ink">{opp.title || "Unavailable"}</h2><div className="mt-3 flex flex-wrap gap-3"><Link to={`/opportunities?open=${opp.id}`} className="text-xs font-semibold text-teal-300">View details</Link>{opp.registration_url ? <a href={opp.registration_url} target="_blank" rel="noreferrer" className="text-xs font-semibold text-teal-300">Apply ↗</a> : <span className="text-xs text-ink-muted">Application link unavailable</span>}<button onClick={() => remove(opp.id)} className="text-xs text-ink-muted hover:text-amber-300">Remove</button></div></div>)}
      {FIELD_NAMES.map((field) => <><div key={`${field}-label`} className="border-t border-navy-700 bg-navy-900 p-4 text-xs font-medium text-ink-muted">{field}</div>{selected.map((opp) => <div key={`${field}-${opp.id}`} className="border-l border-t border-navy-700 bg-navy-800/70 p-4 text-sm leading-6 text-ink">{valueFor(opp, field)}</div>)}</>)}
    </div></div>}
  </main></AppShell>;
}
