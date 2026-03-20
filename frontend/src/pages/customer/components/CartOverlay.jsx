import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import client from '../../../api/client'

export default function CartOverlay({ cart, total, onUpdateQuantity, onClear, onClose, onOrderSuccess }) {
  const [isOrdering, setIsOrdering] = useState(false)
  const [orderResult, setOrderResult] = useState(null)
  const navigate = useNavigate()

  const handleOrder = async () => {
    if (cart.length === 0) return
    setIsOrdering(true)
    try {
      const res = await client.post('/orders/customer', {
        table_id: 0, // server uses JWT table_id
        items: cart.map(c => ({ menu_item_id: c.menu_item_id, quantity: c.quantity })),
      })
      setOrderResult(res.data)
      setTimeout(() => {
        onOrderSuccess()
        navigate('/customer')
      }, 5000)
    } catch (err) {
      alert(err.response?.data?.detail || '주문에 실패했습니다')
    } finally {
      setIsOrdering(false)
    }
  }

  if (orderResult) {
    return (
      <div className="fixed inset-0 bg-black/70 flex items-center justify-center z-50">
        <div className="bg-slate-800 rounded-xl p-8 text-center max-w-sm border border-amber-500">
          <div className="text-5xl mb-4">✅</div>
          <h2 className="text-2xl font-bold text-amber-400 mb-2">주문 완료!</h2>
          <p className="text-slate-300 text-lg mb-1">주문번호: {orderResult.order_number}</p>
          <p className="text-amber-400 font-bold text-xl mb-4">{orderResult.total_amount?.toLocaleString()}원</p>
          <p className="text-slate-400 text-sm">5초 후 메뉴 화면으로 이동합니다</p>
          <button onClick={() => { onOrderSuccess(); navigate('/customer') }}
            data-testid="order-success-confirm"
            className="mt-4 px-6 py-2 bg-amber-500 text-slate-900 rounded-lg font-bold hover:bg-amber-400">
            확인
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="fixed inset-0 bg-black/70 flex items-end justify-center z-50" onClick={onClose}>
      <div className="bg-slate-800 rounded-t-xl w-full max-w-lg max-h-[80vh] overflow-hidden border-t border-slate-600"
        onClick={(e) => e.stopPropagation()}>
        <div className="p-4 border-b border-slate-700 flex justify-between items-center">
          <h2 className="text-lg font-bold text-amber-400">장바구니</h2>
          <div className="flex gap-2">
            <button onClick={onClear} className="text-xs text-slate-400 hover:text-red-400">비우기</button>
            <button onClick={onClose} className="text-slate-400 hover:text-white text-xl">×</button>
          </div>
        </div>

        <div className="overflow-y-auto max-h-[50vh] p-4 space-y-3">
          {cart.map((item) => (
            <div key={item.menu_item_id} className="flex justify-between items-center">
              <div>
                <p className="text-white text-sm font-medium">{item.menu_name}</p>
                <p className="text-amber-400 text-xs">{item.unit_price.toLocaleString()}원</p>
              </div>
              <div className="flex items-center gap-2">
                <button data-testid={`cart-decrease-${item.menu_item_id}`}
                  onClick={() => onUpdateQuantity(item.menu_item_id, item.quantity - 1)}
                  className="w-8 h-8 bg-slate-700 text-white rounded-full hover:bg-slate-600 text-lg">−</button>
                <span className="text-white w-6 text-center">{item.quantity}</span>
                <button data-testid={`cart-increase-${item.menu_item_id}`}
                  onClick={() => onUpdateQuantity(item.menu_item_id, item.quantity + 1)}
                  className="w-8 h-8 bg-slate-700 text-white rounded-full hover:bg-slate-600 text-lg">+</button>
              </div>
            </div>
          ))}
        </div>

        <div className="p-4 border-t border-slate-700">
          <div className="flex justify-between items-center mb-3">
            <span className="text-slate-300 font-medium">총 금액</span>
            <span className="text-amber-400 font-bold text-xl">{total.toLocaleString()}원</span>
          </div>
          <button data-testid="cart-order-button" onClick={handleOrder} disabled={isOrdering || cart.length === 0}
            className="w-full py-3 bg-amber-500 text-slate-900 rounded-lg font-bold text-lg hover:bg-amber-400 disabled:opacity-50 active:scale-95 transition-all">
            {isOrdering ? '주문 중...' : `주문하기 (${total.toLocaleString()}원)`}
          </button>
        </div>
      </div>
    </div>
  )
}
