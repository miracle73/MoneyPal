import { useEffect, useState } from 'react'
import { fetchPlan } from '../api/client'

type Week = { week: number; focus: string; tasks: string[] }
type Plan = { plan: { weeks: Week[] } }

export default function ActionPlan() {
  const [data, setData] = useState<Plan | null>(null)
  const [err, setErr] = useState<string | null>(null)
  const [done, setDone] = useState<Record<string, boolean>>(() => {
    try {
      return JSON.parse(localStorage.getItem('moneypal_progress') || '{}')
    } catch {
      return {}
    }
  })

  useEffect(() => {
    fetchPlan()
      .then(setData)
      .catch(() => setErr('No plan yet — finish your check-up in Chat first.'))
  }, [])

  function toggle(key: string) {
    const next = { ...done, [key]: !done[key] }
    setDone(next)
    localStorage.setItem('moneypal_progress', JSON.stringify(next))
  }

  if (err) return <div className="max-w-3xl mx-auto px-4 py-10 text-brand-700">{err}</div>
  if (!data) return <div className="max-w-3xl mx-auto px-4 py-10 text-brand-700">Loading...</div>

  return (
    <div className="max-w-4xl mx-auto px-4 py-6 sm:py-8">
      <h2 className="text-2xl sm:text-3xl font-bold text-brand-900">Your 30-day plan</h2>
      <p className="text-sm sm:text-base text-brand-700/80 mt-1">Tick tasks as you go — progress stays on your device.</p>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 sm:gap-5 mt-6">
        {data.plan.weeks.map((w) => (
          <div key={w.week} className="bg-white rounded-2xl border border-brand-100 shadow-sm p-5">
            <div className="flex items-center justify-between">
              <h3 className="font-semibold text-brand-900">Week {w.week}</h3>
              <span className="text-xs bg-brand-100 text-brand-700 px-2 py-0.5 rounded-full">{w.focus}</span>
            </div>
            <ul className="mt-3 space-y-2">
              {w.tasks.map((t, i) => {
                const key = `w${w.week}_${i}`
                const checked = !!done[key]
                return (
                  <li key={key}>
                    <label className="flex items-start gap-2 cursor-pointer">
                      <input
                        type="checkbox"
                        checked={checked}
                        onChange={() => toggle(key)}
                        className="mt-1 accent-brand-600"
                      />
                      <span className={`text-sm ${checked ? 'line-through text-brand-700/50' : 'text-brand-900'}`}>{t}</span>
                    </label>
                  </li>
                )
              })}
            </ul>
          </div>
        ))}
      </div>
    </div>
  )
}
