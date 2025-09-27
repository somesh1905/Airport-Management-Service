import React, { useEffect, useState } from 'react'
import { getFlights, getPassengers, addFlight, askQuery } from './api'
import './styles.css'

const sampleFlight = () => ({
  flight_number: 'AI-999',
  origin: 'Pune',
  destination: 'Delhi',
  departure_time: new Date(Date.now() + 3600_000).toISOString(),
  arrival_time: new Date(Date.now() + 3*3600_000).toISOString(),
  status: 'scheduled',
})

export default function App() {
  const [flights, setFlights] = useState([])
  const [passengers, setPassengers] = useState([])
  const [question, setQuestion] = useState('')
  const [answers, setAnswers] = useState([])
  const [loading, setLoading] = useState(false)

  const refresh = async () => {
    const [f, p] = await Promise.all([getFlights(), getPassengers()])
    setFlights(f)
    setPassengers(p)
  }

  useEffect(() => { refresh() }, [])

  const onAddFlight = async () => {
    await addFlight(sampleFlight())
    await refresh()
  }

  const onAsk = async () => {
    if (!question.trim()) return
    setLoading(true)
    try {
      const res = await askQuery(question)
      setAnswers(res.results || [])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="ams-container">
      <h1 className="ams-title">Airport Management Service</h1>

      <section className="ams-card">
        <div className="ams-section-title">
          <span>Natural Language Query</span>
          <span className="ams-badge">LLM + Vector</span>
        </div>
        <div className="ams-row">
          <input className="ams-input ams-grow" placeholder="Ask e.g. Show flights from Pune to Delhi on Sept 12" value={question} onChange={e => setQuestion(e.target.value)} />
          <button className="ams-btn" onClick={onAsk} disabled={loading}>{loading ? 'Asking...' : 'Ask'}</button>
        </div>
        <ul className="ams-list ams-answer">
          {answers.map((a, i) => (
            <li className="ams-item" key={i}><strong>{a.type}:</strong> {a.summary}</li>
          ))}
        </ul>
      </section>

      <div className="ams-grid">
        <section className="ams-card">
          <div className="ams-section-title">
            <span>Flights</span>
            <span className="ams-badge">Live</span>
          </div>
          <div className="ams-row" style={{ marginBottom: 8 }}>
            <button className="ams-btn" onClick={onAddFlight}>Add Sample Flight</button>
          </div>
          <ul className="ams-list">
            {flights.map(f => (
              <li className="ams-item" key={f.id}>
                {f.flight_number} — {f.origin} → {f.destination} | dep {new Date(f.departure_time).toLocaleString()} | arr {new Date(f.arrival_time).toLocaleString()} | {f.status}
              </li>
            ))}
          </ul>
        </section>

        <section className="ams-card">
          <div className="ams-section-title">
            <span>Passengers</span>
          </div>
          <ul className="ams-list">
            {passengers.map(p => (
              <li className="ams-item" key={p.id}>{p.first_name} {p.last_name} — {p.email || 'n/a'} {p.flight_id ? `(Flight: ${p.flight_id})` : ''}</li>
            ))}
          </ul>
        </section>
      </div>

      <div className="ams-footer">Made with FastAPI · Weaviate · LangChain · React</div>
    </div>
  )
}


