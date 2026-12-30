import { useEffect, useLayoutEffect, useRef } from 'react'
import { useLocation, useNavigationType } from 'react-router-dom'

const STORAGE_KEY = 'bearlingo:scroll-positions'
type Positions = Record<string, number>

function readPositions(): Positions {
  try {
    const parsed: unknown = JSON.parse(sessionStorage.getItem(STORAGE_KEY) ?? '{}')
    return parsed && typeof parsed === 'object' ? parsed as Positions : {}
  } catch {
    return {}
  }
}

function writePositions(positions: Positions) {
  try { sessionStorage.setItem(STORAGE_KEY, JSON.stringify(positions)) } catch { /* storage may be unavailable */ }
}

/**
 * Keeps scroll position per history entry: new navigations start at the top,
 * Back/Forward restores the previous position once lazy route content has mounted.
 */
export function useScrollRestoration() {
  const location = useLocation()
  const navigationType = useNavigationType()
  const positions = useRef<Positions | null>(null)
  if (positions.current === null) positions.current = readPositions()
  const activeKey = useRef(location.key)
  const activeY = useRef(0)
  const cancelRestore = useRef<() => void>(() => {})

  useEffect(() => {
    if (!('scrollRestoration' in history)) return
    const previous = history.scrollRestoration
    history.scrollRestoration = 'manual'
    return () => { history.scrollRestoration = previous }
  }, [])

  useEffect(() => {
    let frame = 0
    const record = () => {
      frame = 0
      const y = window.scrollY
      activeY.current = y
      positions.current![activeKey.current] = y
    }
    const onScroll = () => { if (!frame) frame = requestAnimationFrame(record) }
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => {
      window.removeEventListener('scroll', onScroll)
      if (frame) cancelAnimationFrame(frame)
    }
  }, [])

  useLayoutEffect(() => {
    cancelRestore.current()
    const saved = positions.current!
    if (activeKey.current !== location.key) {
      saved[activeKey.current] = activeY.current
      activeKey.current = location.key
      activeY.current = 0
      writePositions(saved)
    }
    if (navigationType !== 'POP') {
      window.scrollTo(0, 0)
      saved[location.key] = 0
      activeY.current = 0
      return
    }
    const target = saved[location.key] ?? 0
    if (target <= 0) { window.scrollTo(0, 0); return }

    // Lazy route chunks can mount after this effect; keep trying until the document is tall enough.
    let frame = 0
    let cancelled = false
    const startedAt = performance.now()
    const attempt = () => {
      if (cancelled) return
      window.scrollTo(0, target)
      if (Math.abs(window.scrollY - target) <= 1 || performance.now() - startedAt > 1500) return
      frame = requestAnimationFrame(attempt)
    }
    cancelRestore.current = () => {
      cancelled = true
      if (frame) cancelAnimationFrame(frame)
      cancelRestore.current = () => {}
    }
    attempt()
  }, [location.key, navigationType])
}
