import { useEffect, useState } from 'react'
import api from '../lib/api'
import type { Match, Tip } from '../types'
import { Lock, Clock } from 'lucide-react'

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

function isPast(kickoff: string) {
  return new Date(kickoff + 'Z') <= new Date()
}

function formatDate(kickoff: string) {
  const d = new Date(kickoff + 'Z')
  return d.toLocaleDateString('sv-SE', { weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })
}

export default function MatchesPage() {
  const [matches, setMatches] = useState<Match[]>([])
  const [myTips, setMyTips] = useState<Record<number, Tip>>({})
  const [inputs, setInputs] = useState<Record<number, [string, string]>>({})
  const [saving, setSaving] = useState<number | null>(null)
  const [activeGroup, setActiveGroup] = useState<string>('A')

  useEffect(() => {
    api.get<Match[]>('/matches/?stage=group').then((r) => setMatches(r.data))
    api.get<Tip[]>('/tips/my').then((r) => {
      const map: Record<number, Tip> = {}
      r.data.forEach((t) => (map[t.match_id] = t))
      setMyTips(map)
    })
  }, [])

  const groups = [...new Set(matches.map((m) => m.group))].sort()

  async function saveTip(matchId: number) {
    const [h, a] = inputs[matchId] ?? []
    if (h === undefined || a === undefined || h === '' || a === '') return
    setSaving(matchId)
    try {
      const r = await api.put<Tip>(`/tips/${matchId}`, {
        home_goals: parseInt(h),
        away_goals: parseInt(a),
      })
      setMyTips((prev) => ({ ...prev, [matchId]: r.data }))
      setInputs((prev) => { const n = { ...prev }; delete n[matchId]; return n })
    } finally {
      setSaving(null)
    }
  }

  function pointsBadge(points: number) {
    if (points === 3) return <span className="bg-green-500 text-white text-xs px-1.5 py-0.5 rounded font-bold">+3</span>
    if (points === 1) return <span className="bg-yellow-500 text-slate-900 text-xs px-1.5 py-0.5 rounded font-bold">+1</span>
    return <span className="bg-red-500/20 text-red-400 text-xs px-1.5 py-0.5 rounded font-bold">0</span>
  }

  const groupMatches = matches.filter((m) => m.group === activeGroup)

  return (
    <div className="max-w-5xl mx-auto p-4">
      <h2 className="text-2xl font-bold text-white mb-4">Gruppspelet</h2>

      <div className="flex flex-wrap gap-2 mb-6">
        {groups.map((g) => (
          <button
            key={g}
            onClick={() => setActiveGroup(g)}
            className={`px-4 py-1.5 rounded-full text-sm font-semibold transition-colors ${
              activeGroup === g
                ? 'bg-yellow-500 text-slate-900'
                : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
            }`}
          >
            Grupp {g}
          </button>
        ))}
      </div>

      <div className="space-y-3">
        {groupMatches.map((match) => {
          const past = isPast(match.kickoff)
          const tip = myTips[match.id]
          const [ih, ia] = inputs[match.id] ?? [
            tip ? String(tip.home_goals) : '',
            tip ? String(tip.away_goals) : '',
          ]
          const dirty =
            tip
              ? ih !== String(tip.home_goals) || ia !== String(tip.away_goals)
              : ih !== '' || ia !== ''

          return (
            <div
              key={match.id}
              className="bg-slate-800 border border-slate-700 rounded-xl p-4 flex flex-col sm:flex-row sm:items-center gap-3"
            >
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2 text-xs text-slate-400 mb-1">
                  <Clock className="w-3 h-3" />
                  {formatDate(match.kickoff)}
                  {match.venue && <span className="truncate">· {match.venue}</span>}
                </div>
                <div className="flex items-center gap-2 font-semibold text-white text-lg">
                  <span>{flag(match.home_team)}</span>
                  <span className="flex-1">{match.home_team}</span>
                  {match.result_locked ? (
                    <span className="text-yellow-400 font-bold mx-2">
                      {match.home_goals} – {match.away_goals}
                    </span>
                  ) : (
                    <span className="text-slate-500 mx-2">vs</span>
                  )}
                  <span className="flex-1 text-right">{match.away_team}</span>
                  <span>{flag(match.away_team)}</span>
                </div>
              </div>

              <div className="flex items-center gap-2 shrink-0">
                {past ? (
                  tip ? (
                    <div className="flex items-center gap-2">
                      <span className="text-slate-300 text-sm">
                        {tip.home_goals}–{tip.away_goals}
                      </span>
                      {match.result_locked && pointsBadge(tip.points)}
                    </div>
                  ) : (
                    <span className="flex items-center gap-1 text-slate-500 text-sm">
                      <Lock className="w-3 h-3" /> Stängt
                    </span>
                  )
                ) : (
                  <div className="flex items-center gap-1">
                    <input
                      type="number"
                      min={0}
                      max={20}
                      value={ih}
                      onChange={(e) =>
                        setInputs((p) => ({ ...p, [match.id]: [e.target.value, ia] }))
                      }
                      className="w-10 text-center bg-slate-700 border border-slate-600 rounded-lg py-1 text-white focus:outline-none focus:border-yellow-500"
                    />
                    <span className="text-slate-400">–</span>
                    <input
                      type="number"
                      min={0}
                      max={20}
                      value={ia}
                      onChange={(e) =>
                        setInputs((p) => ({ ...p, [match.id]: [ih, e.target.value] }))
                      }
                      className="w-10 text-center bg-slate-700 border border-slate-600 rounded-lg py-1 text-white focus:outline-none focus:border-yellow-500"
                    />
                    <button
                      onClick={() => saveTip(match.id)}
                      disabled={!dirty || saving === match.id}
                      className="px-3 py-1 bg-yellow-500 hover:bg-yellow-400 disabled:opacity-40 text-slate-900 font-semibold text-sm rounded-lg transition-colors"
                    >
                      {saving === match.id ? '...' : tip ? 'Upd.' : 'Spara'}
                    </button>
                  </div>
                )}
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
