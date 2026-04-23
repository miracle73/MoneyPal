import { Link } from 'react-router-dom'

const features = [
  { title: 'Built for Naija', desc: 'Naira inflation, japa goals, black tax & ajo — all baked in.' },
  { title: '4 AI Agents', desc: 'Profiler, Diagnostic, Advisor & Action — each an expert.' },
  { title: '30-Day Plan', desc: 'Weekly check-ins to actually move the needle.' },
]

export default function Landing() {
  return (
    <div className="max-w-5xl mx-auto px-4">
      <section className="py-10 sm:py-20 text-center">
        <h1 className="text-3xl sm:text-5xl md:text-6xl font-extrabold text-brand-900 leading-tight">
          Your AI <span className="text-brand-600">money pal</span>.
        </h1>
        <p className="mt-4 sm:mt-5 text-base sm:text-lg text-brand-700/80 max-w-2xl mx-auto">
          Emergency funds, debt freedom and starter investing — guided by AI that actually
          understands the Nigerian economy.
        </p>
        <Link
          to="/chat"
          className="inline-block mt-6 sm:mt-8 bg-brand-600 hover:bg-brand-700 text-white font-semibold px-6 sm:px-7 py-3 rounded-xl shadow-md transition text-sm sm:text-base"
        >
          Start your free check-up
        </Link>
      </section>

      <section className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 sm:gap-5 pb-12 sm:pb-20">
        {features.map((f) => (
          <div key={f.title} className="bg-white rounded-2xl p-6 border border-brand-100 shadow-sm">
            <h3 className="font-semibold text-brand-900 text-lg">{f.title}</h3>
            <p className="text-sm text-brand-700/80 mt-2">{f.desc}</p>
          </div>
        ))}
      </section>
    </div>
  )
}
