import { useEffect, useRef, useCallback } from 'react'

export default function useSSE(onEvent) {
  const eventSourceRef = useRef(null)

  const connect = useCallback(() => {
    const token = localStorage.getItem('token')
    if (!token) return

    if (eventSourceRef.current) {
      eventSourceRef.current.close()
    }

    const es = new EventSource(`/api/v1/sse/connect?token=${token}`)

    es.onopen = () => console.log('SSE connected')
    es.onerror = () => {
      es.close()
      setTimeout(connect, 3000)
    }

    const eventTypes = [
      'order:new', 'order:status', 'order:deleted',
      'table:completed', 'group:changed',
      'cart:updated', 'cart:locked',
    ]

    eventTypes.forEach((type) => {
      es.addEventListener(type, (e) => {
        try {
          const data = JSON.parse(e.data)
          onEvent(type, data)
        } catch (err) {
          console.error('SSE parse error:', err)
        }
      })
    })

    eventSourceRef.current = es
  }, [onEvent])

  useEffect(() => {
    connect()
    return () => {
      if (eventSourceRef.current) {
        eventSourceRef.current.close()
      }
    }
  }, [connect])
}
