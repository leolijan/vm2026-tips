import { useEffect, useState } from 'react'
import api from '../lib/api'
import type { LeaderboardEntry } from '../types'
import { useAuth } from '../hooks/useAuth'
import { RefreshCw } from 'lucide-react'

const MEDALS = ['🥇', '🥈', '🥉']

export default function LeaderboardPage() {
  const { user } = useAuth()
  const [board, setBoard] = useState<LeaderboardEntry[]>([])
  const [loading, setLoading] = useState(true)

  const load = () => {
    setLoading(true)
    api
      .get<LeaderboardEntry[]>('/leaderboard/')
      .then((r) => setBoard(r.data))
      .finally(() => setLoading(false))
  }

  useEffect(load, [])

  return (
    <div className="max-w-3xl mx-auto p-4">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold text-white">Ledartavla</h2>
        <button
          onClick={load}
          className="flex items-center gap-1.5 text-slate-400 hover:text-white text-sm transition-colors"
        >
          <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
          Uppdatera
        </button>
      </div>

      {board.length === 0 && !loading ? (
        <p className="text-slate-400 text-center py-12">Inga tips registrerade ännu.</p>
      ) : (
        <div className="space-y-2">
          {board.map((entry) => {
            const isMe = entry.user_id === user?.id
            const medal = MEDALS[entry.rank - 1] ?? null

            return (
              <div
                key={entry.user_id}
                className={`flex items-center gap-4 px-4 py-3 rounded-xl border transition-colors ${
                  isMe
                    ? 'bg-yellow-500/10 border-yellow-500/40'
                    : 'bg-slate-800 border-slate-700'
                }`}
              >
                <div className="w-8 text-center text-lg font-bold">
                  {medal ?? <span className="text-slate-500 text-sm">#{entry.rank}</span>}
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <span className={`font-semibold truncate ${isMe ? 'text-yellow-400' : 'text-white'}`}>
                      {entry.username}
                    </span>
                    {isMe && <span className="text-xs text-yellow-500 bg-yellow-500/20 px-1.5 py-0.5 rounded">Du</span>}
                  </div>
                  <div className="flex gap-3 mt-0.5 text-xs text-slate-400">
                    <span>Tippar: {entry.tipped}</span>
                    <span className="text-green-400">Exakt: {entry.correct_score}</span>
                    <span className="text-yellow-400">Utfall: {entry.correct_outcome}</span>
                  </div>
                </div>

                <div className="text-2xl font-bold text-white tabular-nums">
                  {entry.points}
                  <span className="text-sm font-normal text-slate-400"> p</span>
                </div>
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}
