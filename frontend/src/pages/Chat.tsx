import { useEffect, useRef, useState } from 'react'
import ChatBubble from '../components/ChatBubble'
import { sendChat } from '../api/client'

type Msg = { role: 'user' | 'assistant'; content: string; agent?: string }

export default function Chat() {
  const [messages, setMessages] = useState<Msg[]>([
    { role: 'assistant', agent: 'Profiler', content: "Hey! I'm MoneyPal. Let's build your money plan together. First — what's your monthly take-home income (NGN)?" },
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const endRef = useRef<HTMLDivElement | null>(null)

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  async function send() {
    const text = input.trim()
    if (!text || loading) return
    setInput('')
    setError(null)
    setMessages((m) => [...m, { role: 'user', content: text }])
    setLoading(true)
    try {
      const res = await sendChat(text)
      setMessages((m) => [...m, { role: 'assistant', agent: res.agent, content: res.reply }])
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : 'Network error'
      setError(msg)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-3xl mx-auto px-3 sm:px-4 py-4 sm:py-6 flex flex-col h-[calc(100dvh-11rem)] sm:h-[calc(100dvh-9rem)]">
      <div className="flex-1 overflow-y-auto space-y-3 pr-1">
        {messages.map((m, i) => (
          <ChatBubble key={i} role={m.role} content={m.content} agent={m.agent} />
        ))}
        {loading && <ChatBubble role="assistant" agent="Profiler" content="Thinking..." />}
        <div ref={endRef} />
      </div>

      {error && <div className="text-red-600 text-sm py-2">{error}</div>}

      <div className="mt-3 flex gap-2 bg-white rounded-2xl border border-brand-100 p-2 shadow-sm">
        <input
          className="flex-1 px-3 py-2 outline-none bg-transparent text-brand-900"
          placeholder="Type your reply..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
              e.preventDefault()
              send()
            }
          }}
        />
        <button
          onClick={send}
          disabled={loading}
          className="bg-brand-600 hover:bg-brand-700 disabled:opacity-50 text-white font-semibold px-5 rounded-xl"
        >
          Send
        </button>
      </div>
    </div>
  )
}
