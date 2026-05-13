export interface User {
  id: number
  username: string
  is_admin: boolean
}

export interface Match {
  id: number
  match_number: number
  group: string
  stage: string
  home_team: string
  away_team: string
  kickoff: string
  venue: string | null
  home_goals: number | null
  away_goals: number | null
  result_locked: boolean
}

export interface Tip {
  id: number
  match_id: number
  home_goals: number
  away_goals: number
  points: number
}

export interface LeaderboardEntry {
  rank: number
  user_id: number
  username: string
  points: number
  correct_score: number
  correct_outcome: number
  tipped: number
}

export interface MatchTip {
  username: string
  home_goals: number
  away_goals: number
  points: number | null
}
