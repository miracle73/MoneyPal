type Props = { agent: string }

const colors: Record<string, string> = {
  Profiler: 'bg-blue-100 text-blue-800',
  Diagnostic: 'bg-amber-100 text-amber-800',
  Advisor: 'bg-brand-100 text-brand-700',
  Action: 'bg-purple-100 text-purple-800',
}

export default function AgentIndicator({ agent }: Props) {
  const cls = colors[agent] || 'bg-gray-100 text-gray-700'
  return (
    <span className={`inline-flex items-center gap-1 text-xs font-medium px-2 py-0.5 rounded-full ${cls}`}>
      <span className="w-1.5 h-1.5 rounded-full bg-current" />
      {agent} Agent
    </span>
  )
}
