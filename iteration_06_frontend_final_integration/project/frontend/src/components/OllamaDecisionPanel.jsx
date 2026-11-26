import React from 'react';
import { CheckCircle2, ShieldCheck, X } from 'lucide-react';

export default function OllamaDecisionPanel({ decisions, loading, onClose }) {
  if (!decisions) return null;

  return (
    <section className="py-8 bg-slate-50 border-y border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6">
        <div className="saas-card p-6 sm:p-8">
          <div className="flex items-start justify-between gap-4 border-b border-slate-100 pb-5">
            <div>
              <span className="text-xs font-mono font-bold tracking-widest text-emerald-700 uppercase bg-emerald-50 px-3 py-1 rounded-full border border-emerald-200">Ollama decisions</span>
              <h2 className="text-2xl font-black font-heading text-slate-950 mt-3">Automatically resolved contradictions</h2>
              <p className="text-sm text-slate-600 mt-1">Each pair shows the statement retained by local Ollama and the conflicting statement removed from the refined dataset.</p>
            </div>
            <button onClick={onClose} className="p-2 text-slate-500 hover:text-slate-900" aria-label="Close Ollama decisions"><X className="w-5 h-5" /></button>
          </div>

          {loading ? (
            <p className="py-8 text-sm text-slate-500">Loading Ollama decisions…</p>
          ) : decisions.length === 0 ? (
            <div className="py-8 text-center text-slate-600">
              <CheckCircle2 className="w-8 h-8 text-emerald-600 mx-auto mb-2" />
              <p>No contradictions were automatically resolved by local Ollama for this dataset.</p>
            </div>
          ) : (
            <div className="mt-6 space-y-5">
              {decisions.map((decision, index) => (
                <article key={`${decision.case_number ?? 'case'}-${index}`} className="border border-slate-200 rounded-2xl overflow-hidden">
                  <div className="px-5 py-3 bg-slate-50 border-b border-slate-200 flex items-center gap-2 text-xs font-mono font-bold text-slate-700 uppercase">
                    <ShieldCheck className="w-4 h-4 text-emerald-600" />
                    Ollama decision {decision.case_number ?? index + 1}
                  </div>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-px bg-slate-200">
                    <DecisionStatement label="Kept statement" text={decision.kept_statement} retained />
                    <DecisionStatement label="Removed statement" text={decision.removed_statement} />
                  </div>
                </article>
              ))}
            </div>
          )}
        </div>
      </div>
    </section>
  );
}

function DecisionStatement({ label, text, retained = false }) {
  return (
    <div className="bg-white p-5">
      <span className={`text-xs font-mono font-bold uppercase tracking-wider ${retained ? 'text-emerald-700' : 'text-rose-700'}`}>{label}</span>
      <p className="mt-3 text-sm leading-6 text-slate-800">{text}</p>
    </div>
  );
}
