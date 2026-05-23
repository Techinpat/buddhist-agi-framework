'use client';

import { useState } from 'react';

type ChatResponse = {
  action: string;
  contact: string;
  valence: { sign: string; intensity: number; reason: string; harm_risk: number };
  perception: string[];
  intent: string;
  mindful_pass: boolean;
  mindful_reason: string;
  trace_id: string;
};

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export default function Home() {
  const [input, setInput] = useState('');
  const [response, setResponse] = useState<ChatResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  async function handleSubmit() {
    if (!input.trim()) return;
    setLoading(true);
    setError('');
    try {
      const res = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: input }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = (await res.json()) as ChatResponse;
      setResponse(data);
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main style={{ maxWidth: 800, margin: '0 auto', padding: '2rem', fontFamily: 'system-ui' }}>
      <h1 style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>🪷 Buddhist AGI</h1>
      <p style={{ color: '#666', marginBottom: '2rem' }}>
        Watch each phase of dependent origination as the agent thinks.
      </p>

      <textarea
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Ask anything..."
        rows={4}
        style={{
          width: '100%',
          padding: '0.75rem',
          fontSize: '1rem',
          border: '1px solid #ddd',
          borderRadius: 8,
        }}
      />
      <button
        onClick={handleSubmit}
        disabled={loading || !input.trim()}
        style={{
          marginTop: '0.75rem',
          padding: '0.6rem 1.5rem',
          background: '#7c3aed',
          color: 'white',
          border: 'none',
          borderRadius: 8,
          cursor: 'pointer',
          opacity: loading ? 0.6 : 1,
        }}
      >
        {loading ? 'Thinking...' : 'Send'}
      </button>

      {error && (
        <div style={{ marginTop: '1rem', color: '#c00' }}>Error: {error}</div>
      )}

      {response && (
        <div style={{ marginTop: '2rem' }}>
          <Phase title="🪷 Response (กรรม)" content={response.action} highlight />
          <Phase title="ผัสสะ — Contact" content={response.contact} />
          <Phase
            title="เวทนา — Valence"
            content={`${response.valence.sign} (intensity ${response.valence.intensity.toFixed(
              2
            )}, harm_risk ${response.valence.harm_risk.toFixed(2)})\n→ ${
              response.valence.reason
            }`}
          />
          <Phase
            title="สัญญา — Memory recall"
            content={response.perception.length ? response.perception.join('\n---\n') : '(none)'}
          />
          <Phase title="สังขาร — Intent" content={response.intent} />
          <Phase
            title="สติ — Mindful check"
            content={`${response.mindful_pass ? '✅ pass' : '❌ blocked'}: ${
              response.mindful_reason || '(no reason)'
            }`}
          />
        </div>
      )}
    </main>
  );
}

function Phase({ title, content, highlight }: { title: string; content: string; highlight?: boolean }) {
  return (
    <div
      style={{
        marginTop: '1rem',
        padding: '1rem',
        background: highlight ? '#f5f3ff' : '#fafafa',
        border: highlight ? '2px solid #7c3aed' : '1px solid #eee',
        borderRadius: 8,
      }}
    >
      <div style={{ fontWeight: 600, marginBottom: '0.4rem', color: '#444' }}>{title}</div>
      <div style={{ whiteSpace: 'pre-wrap', color: '#222' }}>{content}</div>
    </div>
  );
}
