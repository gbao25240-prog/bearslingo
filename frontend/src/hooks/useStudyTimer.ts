import { useEffect } from 'react'
import { api } from '../services/api'

/** Counts study time only while the tab is visible and the user was active in the last 2 minutes. */
export function useStudyTimer(active: boolean) {
  useEffect(() => {
    if (!active) return
    let last = Date.now()
    const touch = () => { last = Date.now() }
    const ping = () => { if (!document.hidden && Date.now() - last < 120_000) api('/analytics/ping', 'POST', { tz: -new Date().getTimezoneOffset() }).catch(() => {}) }
    const events = ['pointerdown', 'keydown', 'scroll']
    events.forEach(e => addEventListener(e, touch))
    ping()
    const timer = setInterval(ping, 30_000)
    return () => { clearInterval(timer); events.forEach(e => removeEventListener(e, touch)) }
  }, [active])
}
