import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Landing from './pages/Landing'
import Chat from './pages/Chat'
import Profile from './pages/Profile'
import ActionPlan from './pages/ActionPlan'

export default function App() {
  return (
    <div className="min-h-full flex flex-col">
      <Navbar />
      <main className="flex-1">
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/chat" element={<Chat />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/action-plan" element={<ActionPlan />} />
        </Routes>
      </main>
      <footer className="text-center text-xs text-brand-700/70 py-4">
        MoneyPal &middot; Built for young Africans
      </footer>
    </div>
  )
}
