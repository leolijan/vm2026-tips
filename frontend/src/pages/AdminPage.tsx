import { useEffect, useState } from 'react'
import api from '../lib/api'
import type { Match } from '../types'
import { CheckCircle } from 'lucide-react'

const FLAGS: Record<string, string> = {
  Mexico: '🇲🇽', USA: '🇺🇸', Canada: '🇨🇦', Ecuador: '🇪🇨',
  Argentina: '🇦🇷', Chile: '🇨🇱', Peru: '🇵🇪', Australia: '🇦🇺',
  France: '🇫🇷', 'Saudi Arabia': '🇸🇦', Morocco: '🇲🇦', Senegal: '🇸🇳',
  England: '🏴󠁧󠁢󠁥󠁮󠁧󠁿', Netherlands: '🇳🇱', 'Ivory Coast': '🇨🇮', Wales: '🏴󠁧󠁢󠁷󠁬󠁳󠁿',
  Spain: '🇪🇸', Serbia: '🇷🇸', Turkey: '🇹🇷', Japan: '🇯🇵',
  Brazil: '🇧🇷', Venezuela: '🇻🇪', Colombia: '🇨🇴', Bolivia: '🇧🇴',
  Germany: '🇩🇪', Denmark: '🇩🇰', Nigeria: '🇳🇬', 'IR Iran': '🇮🇷',
  Portugal: '🇵🇹', Croatia: '🇭🇷', 'South Korea': '🇰🇷', Angola: '🇦🇴',
}
function flag(team: string) { return FLAGS[team] ?? '🏳️' }

export default function AdminPage() {
  const [matches, setMatches] = useState<Match[]>([])
  const [inputs, setInputs] = useState<Record<number, [string, string]>>({})
  const [saving, setSaving] = useState<number | null>(null)

  useEffect(() => {
    api.get<Match[]>('/matches/?stage=group').then((r) => setMatches(r.data))
  }, [])

  async function setResult(match: Match) {
    const [h, a] = inputs[match.id] ?? []
    if (h === undefined || a === undefined) return
    setSaving(match.id)
    try {
      const r = await api.post<Match>(`/matches/${match.id}/result`, {
        home_goals: parseInt(h),
        away_goals: parseInt(a),
      })
      setMatches((prev) => prev.map((m) => (m.id === match.id ? r.data : m)))
      setInputs((prev) => { const n = { ...prev }; delete n[match.id]; return n })
    } finally {
      setSaving(null)
    }
  }

  return (
    <div className="max-w-4xl mx-auto p-4">
      <h2 className="text-2xl font-bold text-white mb-2">Admin – Ange resultat</h2>
      <p className="text-slate-400 text-sm mb-6">
        Ange verkliga matchresultat så beräknas poäng automatiskt.
      </p>

      <div className="space-y-2">
        {matches.map((match) => {
          const [ih, ia] = inputs[match.id] ?? [
            match.home_goals !== null ? String(match.home_goals) : '',
            match.away_goals !== null ? String(match.away_goals) : '',
          ]

          return (
            <div key={match.id} className="bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 flex items-center gap-3">
              <span className="text-slate-500 text-sm w-6 text-right">#{match.match_number}</span>
              <span className="text-slate-300 text-xs bg-slate-700 px-1.5 py-0.5 rounded">Grp {match.group}</span>
              <div className="flex-1 font-medium text-white text-sm">
                {flag(match.home_team)} {match.home_team} vs {match.away_team} {flag(match.away_team)}
              </div>

              {match.result_locked && (
                <CheckCircle className="w-4 h-4 text-green-400 shrink-0" />
              )}

              <div className="flex items-center gap-1.5 shrink-0">
                <input
                  type="number"
                  min={0}
                  max={20}
                  value={ih}
                  onChange={(e) => setInputs((p) => ({ ...p, [match.id]: [e.target.value, ia] }))}
                  className="w-10 text-center bg-slate-700 border border-slate-600 rounded-lg py-1 text-white text-sm focus:outline-none focus:border-yellow-500"
                />
                <span className="text-slate-400">–</span>
                <input
                  type="number"
                  min={0}
                  max={20}
                  value={ia}
                  onChange={(e) => setInputs((p) => ({ ...p, [match.id]: [ih, e.target.value] }))}
                  className="w-10 text-center bg-slate-700 border border-slate-600 rounded-lg py-1 text-white text-sm focus:outline-none focus:border-yellow-500"
                />
                <button
                  onClick={() => setResult(match)}
                  disabled={saving === match.id}
                  className="px-2.5 py-1 bg-yellow-500 hover:bg-yellow-400 disabled:opacity-50 text-slate-900 font-bold text-xs rounded-lg transition-colors"
                >
                  {saving === match.id ? '...' : 'Spara'}
                </button>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
