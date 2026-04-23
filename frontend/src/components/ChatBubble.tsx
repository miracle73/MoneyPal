import AgentIndicator from './AgentIndicator'

type Props = {
  role: 'user' | 'assistant'
  content: string
  agent?: string
}

export default function ChatBubble({ role, content, agent }: Props) {
  const mine = role === 'user'
  return (
    <div className={`flex ${mine ? 'justify-end' : 'justify-start'}`}>
      <div
        className={`max-w-[80%] rounded-2xl px-4 py-3 shadow-sm whitespace-pre-wrap text-sm ${
          mine ? 'bg-brand-600 text-white rounded-br-sm' : 'bg-white border border-brand-100 text-brand-900 rounded-bl-sm'
        }`}
      >
        {!mine && agent ? (
          <div className="mb-1">
            <AgentIndicator agent={agent} />
          </div>
        ) : null}
        {content}
      </div>
    </div>
  )
}
