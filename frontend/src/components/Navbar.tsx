import { Link, useLocation } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'
import { Trophy, Calendar, LogOut, Shield } from 'lucide-react'

export default function Navbar() {
  const { user, logout } = useAuth()
  const { pathname } = useLocation()

  const link = (to: string, label: string) => (
    <Link
      to={to}
      className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
        pathname === to
          ? 'bg-yellow-500 text-slate-900'
          : 'text-slate-300 hover:text-white hover:bg-slate-700'
      }`}
    >
      {label}
    </Link>
  )

  return (
    <nav className="bg-slate-800 border-b border-slate-700 px-4 py-3">
      <div className="max-w-5xl mx-auto flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span className="text-2xl">⚽</span>
          <span className="font-bold text-white text-lg">VM 2026 Tips</span>
        </div>
        <div className="flex items-center gap-1">
          <Trophy className="w-4 h-4 text-slate-400 mr-1" />
          {link('/leaderboard', 'Ledartavla')}
          <Calendar className="w-4 h-4 text-slate-400 mr-1 ml-2" />
          {link('/matches', 'Matcher')}
          {user?.is_admin && (
            <>
              <Shield className="w-4 h-4 text-slate-400 mr-1 ml-2" />
              {link('/admin', 'Admin')}
            </>
          )}
        </div>
        <div className="flex items-center gap-3">
          <span className="text-slate-400 text-sm">{user?.username}</span>
          <button
            onClick={logout}
            className="flex items-center gap-1 text-slate-400 hover:text-red-400 text-sm transition-colors"
          >
            <LogOut className="w-4 h-4" />
          </button>
        </div>
      </div>
    </nav>
  )
}
