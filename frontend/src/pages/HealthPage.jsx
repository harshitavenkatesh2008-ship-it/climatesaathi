import { useEffect, useState } from 'react'
import { API_URL } from '../api.js'

export default function HealthPage() {
  const [output, setOutput] = useState('Checking API health…')

  useEffect(() => {
    const controller = new AbortController()

    async function loadHealth() {
      try {
        const response = await fetch(API_URL + '/health', { signal: controller.signal })
        if (!response.ok) {
          throw new Error('HTTP ' + response.status)
        }

        const health = await response.json()
        setOutput(JSON.stringify(health, null, 2))
      } catch (error) {
        if (!controller.signal.aborted) {
          setOutput('Could not check API health (' + error.message + ').')
        }
      }
    }

    loadHealth()
    return () => controller.abort()
  }, [])

  return (
    <main className="p-6">
      <h1 className="mb-3 text-xl font-semibold">API health</h1>
      <pre aria-live="polite">{output}</pre>
    </main>
  )
}
