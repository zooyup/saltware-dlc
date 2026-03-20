import { useState, useEffect, useCallback, useRef } from 'react'
import { useNavigate } from 'react-router-dom'
import client from '../../api/client'

export default function OrderHistoryPage() {
  const [orders, setOrders] = useState([])
  const [nextCursor, setNextCursor] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const observerRef = useRef(null)
  const navigate = useNavigate()

  const fetchOrders = useCallback(async (cursor = null) => {
    setIsLoading(true)
    try {
      const params = cursor ? `?cursor=${cursor}&limit=10` : '?limit=10'
      const res = await client.get(`/orders/customer/session${params}`)
      setOrders(prev => cursor ? [...prev, ...res.data.orders] : res.data.orders)
      setNextCursor(res.data.next_cursor)
    } catch (err) {
      console.error('주문 내역 조회 실패:', err)
    } finally {
      setIsLoading(false)
    }
  }, [])

  useEffect(() => { fetchOrders() }, [fetchOrders])

  // Infinite scroll observer
  useEffect(() => {
    if (!observerRef.current) return
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting && nextCursor && !isLoading) {
        fetchOrders(nextCursor)
      }
    })
    observer.observe(observerRef.current)
    return () => observer.disconnect()
  }, [nextCursor, isLoading, fetchOrders])

  const statusText = { pending: '대기중', preparing: '준비중', completed: '완료' }
  const statusColor = {
    pending: 'bg-yellow-500/20 text-yellow-400',
    preparing: 'bg-blue-500/20 text-blue-400',
    completed: 'bg-green-500/20 text-green-400',
  }

  return (
    <div className="min-h-screen bg-slate-900">
      <header className="bg-slate-800 border-b border-slate-700 p-4 flex items-center gap-3">
        <button onClick={() => navigate('/customer')} className="text-slate-400 hover:text-white text-xl">←</button>
        <h1 className="text-amber-400 font-bold text-lg">주문 내역</h1>
        <span className="ml-auto text-sm text-slate-400">T{localStorage.getItem('table_number') || '?'}</span>
      </header>

      <main className="p-4 space-y-3 max-w-lg mx-auto">
        {orders.length === 0 && !isLoading && (
          <p className="text-center text-slate-500 py-8">주문 내역이 없습니다</p>
        )}

        {orders.map(order => (
          <div key={order.id} className="bg-slate-800 rounded-lg p-4 border border-slate-700">
            <div className="flex justify-between items-center mb-2">
              <div className="flex items-center gap-2">
                <span className="text-white font-medium">{order.order_number}</span>
                {order.table_number && (
                  <span className="px-1.5 py-0.5 rounded text-xs bg-slate-700 text-slate-300">
                    T{order.table_number}
                  </span>
                )}
              </div>
              <span className={`px-2 py-0.5 rounded text-xs font-medium ${statusColor[order.status]}`}>
                {statusText[order.status]}
              </span>
            </div>
            <div className="text-sm text-slate-400 mb-2">
              {order.items?.map((item, i) => (
                <span key={i}>{item.menu_name} x{item.quantity}{i < order.items.length - 1 ? ', ' : ''}</span>
              ))}
            </div>
            <div className="flex justify-between text-xs">
              <span className="text-slate-500">{new Date(order.created_at).toLocaleString('ko-KR')}</span>
              <span className="text-amber-400 font-bold">{order.total_amount?.toLocaleString()}원</span>
            </div>
          </div>
        ))}

        <div ref={observerRef} className="h-4" />
        {isLoading && <p className="text-center text-slate-500 text-sm">로딩 중...</p>}
      </main>
    </div>
  )
}
