import { useEffect, useRef, useState } from 'react'
import { api } from '../services/api'
import type { AudioAssetInfo, ListeningPlaybackCue } from '../types/listening'
import { Button } from './ui'

interface AudioEnginePlayerProps {
  asset: AudioAssetInfo | null
  /** For listening activities whose transcript is locked until submit, fetch playback segments on demand */
  activityIdForCue?: number
  /** For pronunciation drills where target text is visible and ready for direct playback */
  directSegments?: string[]
  speechLangFallback?: string
  onPlayStarted?: (rate: number) => void
  compact?: boolean
}

const RATES = [0.75, 0.9, 1.0, 1.15]

const SOURCE_BADGE_STYLES: Record<string, string> = {
  native_recorded: 'bg-emerald-500/15 text-emerald-800 dark:text-emerald-200 border-emerald-500/30',
  licensed_external: 'bg-sky-500/15 text-sky-800 dark:text-sky-200 border-sky-500/30',
  browser_tts: 'bg-amber-500/15 text-amber-900 dark:text-amber-200 border-amber-500/30',
  text_only: 'bg-bg text-muted border-line',
}

export function AudioEnginePlayer({
  asset,
  activityIdForCue,
  directSegments,
  speechLangFallback = 'en-US',
  onPlayStarted,
  compact = false,
}: AudioEnginePlayerProps) {
  const [state, setState] = useState<'idle' | 'loading' | 'playing' | 'paused'>('idle')
  const [rate, setRate] = useState<number>(1.0)
  const [segmentIndex, setSegmentIndex] = useState(0)
  const [segments, setSegments] = useState<string[]>(directSegments ?? [])
  const [cueSpeechLang, setCueSpeechLang] = useState<string>(asset?.speech_lang || speechLangFallback)
  const [error, setError] = useState('')
  const runIdRef = useRef(0)
  const audioElRef = useRef<HTMLAudioElement | null>(null)

  const sourceType = asset?.source_type ?? (directSegments?.length ? 'browser_tts' : 'text_only')
  const speechSupported = typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined'

  useEffect(() => {
    setSegments(directSegments ?? [])
    setCueSpeechLang(asset?.speech_lang || speechLangFallback)
    setSegmentIndex(0)
    setState('idle')
    setError('')
    runIdRef.current++
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel()
    }
    return () => {
      runIdRef.current++
      if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel()
      }
    }
  }, [asset?.id, activityIdForCue, speechLangFallback, directSegments?.join('|')])

  useEffect(() => {
    if (audioElRef.current) {
      audioElRef.current.playbackRate = rate
    }
  }, [rate])

  const stopTts = () => {
    runIdRef.current++
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel()
    }
    setState('idle')
  }

  const speakSegmentsFrom = (list: string[], langTag: string, startIdx: number, speed: number) => {
    if (!speechSupported) {
      setError('Trình duyệt hiện không hỗ trợ tổng hợp giọng nói (Web Speech TTS). Bạn vẫn có thể học bằng văn bản hoặc mở trên Chrome/Edge/Safari.')
      setState('idle')
      return
    }
    if (!list.length) {
      setError('Không có đoạn thoại để phát.')
      setState('idle')
      return
    }

    window.speechSynthesis.cancel()
    window.speechSynthesis.resume()
    const currentRun = ++runIdRef.current
    const idx = Math.max(0, Math.min(startIdx, list.length - 1))

    const speakOne = (i: number) => {
      if (currentRun !== runIdRef.current) return
      const u = new SpeechSynthesisUtterance(list[i])
      u.lang = langTag
      u.rate = speed

      // Prefer a matching local/system voice if browser exposes voices
      const voices = window.speechSynthesis.getVoices?.() ?? []
      const langPrefix = langTag.split('-')[0].toLowerCase()
      const exactVoice = voices.find(v => v.lang.toLowerCase() === langTag.toLowerCase())
      const prefixVoice = exactVoice ?? voices.find(v => v.lang.toLowerCase().startsWith(langPrefix))
      if (prefixVoice) u.voice = prefixVoice

      u.onend = () => {
        if (currentRun !== runIdRef.current) return
        if (i + 1 < list.length) {
          setSegmentIndex(i + 1)
          speakOne(i + 1)
        } else {
          setSegmentIndex(0)
          setState('idle')
        }
      }
      u.onerror = ev => {
        if (currentRun !== runIdRef.current) return
        if (ev.error === 'interrupted' || ev.error === 'canceled') return
        setState('idle')
        setError(`Không thể phát giọng nói (${langTag}). Thiết bị có thể chưa cài gói giọng đọc cho ngôn ngữ này.`)
      }

      setSegmentIndex(i)
      setState('playing')
      setError('')
      window.speechSynthesis.speak(u)
    }

    onPlayStarted?.(speed)
    speakOne(idx)
  }

  const handlePlayOrPauseTts = async (forceRestart = false) => {
    setError('')
    if (!forceRestart && state === 'playing' && speechSupported) {
      window.speechSynthesis.pause()
      setState('paused')
      return
    }
    if (!forceRestart && state === 'paused' && speechSupported) {
      window.speechSynthesis.resume()
      setState('playing')
      return
    }

    let segs = segments
    let langTag = cueSpeechLang

    if (!segs.length && activityIdForCue) {
      setState('loading')
      try {
        const cue = await api<ListeningPlaybackCue>(`/listening/activities/${activityIdForCue}/playback`, 'POST')
        segs = cue.speech_segments
        langTag = cue.speech_lang || langTag
        setSegments(segs)
        setCueSpeechLang(langTag)
      } catch (e) {
        setState('idle')
        setError((e as Error).message || 'Không thể tải dữ liệu phát âm thanh.')
        return
      }
    }

    speakSegmentsFrom(segs, langTag, forceRestart ? 0 : segmentIndex, rate)
  }

  const badgeStyle = SOURCE_BADGE_STYLES[sourceType] ?? SOURCE_BADGE_STYLES.text_only

  // 1. Native recorded or licensed external HTTPS audio
  if ((sourceType === 'native_recorded' || sourceType === 'licensed_external') && asset?.audio_url) {
    return (
      <div className="grid gap-2.5 rounded-xl border border-line bg-bg/50 p-3.5">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <span className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-medium ${badgeStyle}`}>
            {asset.source_label}
          </span>
          <label className="flex items-center gap-1.5 text-xs text-muted">
            Tốc độ
            <select
              aria-label="Tốc độ phát âm thanh"
              value={rate}
              onChange={e => setRate(Number(e.target.value))}
              className="min-h-11 rounded-xl border border-line bg-surface px-2.5 text-sm text-ink"
            >
              {RATES.map(r => (
                <option key={r} value={r}>{r}x</option>
              ))}
            </select>
          </label>
        </div>
        <audio
          ref={audioElRef}
          controls
          preload="metadata"
          src={asset.audio_url}
          onPlay={() => onPlayStarted?.(rate)}
          className="w-full"
        />
        {!compact && asset && (
          <AudioProvenanceDetails asset={asset} />
        )}
      </div>
    )
  }

  // 2. Text-only fallback
  if (sourceType === 'text_only') {
    return (
      <div className="grid gap-2 rounded-xl border border-line bg-bg/50 p-3.5 text-sm text-muted">
        <span className={`w-fit rounded-full border px-2.5 py-0.5 text-xs font-medium ${badgeStyle}`}>
          {asset?.source_label || 'Chỉ văn bản / Transcript'}
        </span>
        <p className="text-xs">Mục này hiện chưa có tệp âm thanh thu âm và đang ở chế độ văn bản.</p>
      </div>
    )
  }

  // 3. Browser Web Speech TTS (honestly labeled)
  return (
    <div className="grid gap-2.5 rounded-xl border border-line bg-bg/50 p-3.5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <span className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-medium ${badgeStyle}`}>
          {asset?.source_label || 'Tổng hợp giọng nói trình duyệt (Web Speech TTS)'}
        </span>
        {asset?.accent && (
          <span className="text-xs text-muted">{asset.accent}</span>
        )}
      </div>

      {!speechSupported && (
        <p role="status" className="rounded-lg bg-amber-500/10 p-2.5 text-xs text-amber-900 dark:text-amber-200">
          Trình duyệt của bạn không hỗ trợ Web Speech TTS. Hãy dùng Chrome/Edge/Safari để nghe phát âm tự động hoặc luyện đọc theo phần hướng dẫn ngữ âm.
        </p>
      )}

      <div className="flex flex-wrap items-center gap-2">
        <Button
          variant="primary"
          disabled={state === 'loading' || !speechSupported}
          onClick={() => handlePlayOrPauseTts(false)}
          aria-label={state === 'playing' ? 'Tạm dừng phát âm thanh' : 'Phát âm thanh'}
        >
          {state === 'loading'
            ? 'Đang tải…'
            : state === 'playing'
              ? '❚❚ Tạm dừng'
              : state === 'paused'
                ? '▶ Tiếp tục'
                : '▶ Phát nghe'}
        </Button>

        <Button
          variant="ghost"
          disabled={state === 'loading' || !speechSupported}
          onClick={() => handlePlayOrPauseTts(true)}
          aria-label="Phát lại từ đầu"
        >
          ↻ Nghe lại
        </Button>

        {state !== 'idle' && (
          <Button variant="ghost" onClick={stopTts} aria-label="Dừng phát">
            ■ Dừng
          </Button>
        )}

        <label className="ml-auto flex items-center gap-1.5 text-xs text-muted">
          Tốc độ
          <select
            aria-label="Tốc độ đọc TTS"
            value={rate}
            onChange={e => {
              const nextRate = Number(e.target.value)
              setRate(nextRate)
              if (state === 'playing' || state === 'paused') {
                stopTts()
              }
            }}
            className="min-h-11 rounded-xl border border-line bg-surface px-2.5 text-sm text-ink"
          >
            {RATES.map(r => (
              <option key={r} value={r}>
                {r}x{r === 0.75 ? ' (Chậm)' : r === 1.0 ? ' (Chuẩn)' : ''}
              </option>
            ))}
          </select>
        </label>
      </div>

      {segments.length > 1 && (
        <div className="grid gap-1">
          <div className="flex items-center justify-between text-xs text-muted tabular-nums">
            <span>Đoạn thoại {segmentIndex + 1} / {segments.length}</span>
            <span>{cueSpeechLang}</span>
          </div>
          <input
            type="range"
            aria-label="Chọn đoạn thoại để phát"
            min={0}
            max={segments.length - 1}
            value={segmentIndex}
            onChange={e => {
              const idx = Number(e.target.value)
              stopTts()
              setSegmentIndex(idx)
            }}
            className="w-full accent-brand"
          />
        </div>
      )}

      {error && (
        <p role="alert" className="text-xs text-red-600 dark:text-red-400">
          {error}
        </p>
      )}

      {!compact && asset && <AudioProvenanceDetails asset={asset} />}
    </div>
  )
}

function AudioProvenanceDetails({ asset }: { asset: AudioAssetInfo }) {
  return (
    <details className="text-xs text-muted">
      <summary className="cursor-pointer select-none hover:text-ink">
        Thông tin nguồn âm thanh & bản quyền
      </summary>
      <dl className="mt-2 grid gap-1 rounded-lg border border-line bg-surface p-2.5 sm:grid-cols-2">
        <div>
          <dt className="font-semibold text-ink">Phân loại nguồn</dt>
          <dd>{asset.source_label} ({asset.source_type})</dd>
        </div>
        <div>
          <dt className="font-semibold text-ink">Trạng thái âm thanh</dt>
          <dd>
            {asset.is_native_audio
              ? 'Bản thu người bản xứ đã xác minh'
              : 'Chưa có bản thu người bản xứ — đang dùng Web Speech TTS'}
          </dd>
        </div>
        <div>
          <dt className="font-semibold text-ink">Giọng / Ngữ điệu mục tiêu</dt>
          <dd>{asset.accent || asset.speech_lang}</dd>
        </div>
        <div>
          <dt className="font-semibold text-ink">Bản quyền / Nhà cung cấp</dt>
          <dd>{asset.license_info || asset.provider}</dd>
        </div>
      </dl>
    </details>
  )
}
