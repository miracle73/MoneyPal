import { NavLink } from 'react-router-dom'

const link = ({ isActive }: { isActive: boolean }) =>
  `px-3 py-2 rounded-lg text-sm font-medium transition ${
    isActive ? 'bg-brand-600 text-white' : 'text-brand-700 hover:bg-brand-100'
  }`

export default function Navbar() {
  return (
    <nav className="bg-white/80 backdrop-blur border-b border-brand-100 sticky top-0 z-10">
      <div className="max-w-5xl mx-auto px-3 sm:px-4 py-2 sm:py-3 flex flex-col sm:flex-row items-center sm:items-center justify-between gap-2">
        <NavLink to="/" className="flex items-center gap-2">
          <span className="w-8 h-8 rounded-lg bg-brand-600 text-white grid place-items-center font-bold">M</span>
          <span className="font-semibold text-brand-900">MoneyPal</span>
        </NavLink>
        <div className="flex flex-wrap justify-center gap-1">
          <NavLink to="/" end className={link}>Home</NavLink>
          <NavLink to="/chat" className={link}>Chat</NavLink>
          <NavLink to="/profile" className={link}>Profile</NavLink>
          <NavLink to="/action-plan" className={link}>Plan</NavLink>
        </div>
      </div>
    </nav>
  )
}
