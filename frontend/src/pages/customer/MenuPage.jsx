import { useState, useEffect, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import client from '../../api/client'
import CartOverlay from './components/CartOverlay'

export default function MenuPage() {
  const [categories, setCategories] = useState([])
  const [items, setItems] = useState([])
  const [selectedCatId, setSelectedCatId] = useState(null)
  const [cart, setCart] = useState(() => {
    const saved = localStorage.getItem('local_cart')
    return saved ? JSON.parse(saved) : []
  })
  const [showCart, setShowCart] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    const fetchCategories = async () => {
      const res = await client.get('/menus/categories')
      setCategories(res.data)
      if (res.data.length > 0) setSelectedCatId(res.data[0].id)
    }
    fetchCategories()
  }, [])

  useEffect(() => {
    if (!selectedCatId) return
    const fetchItems = async () => {
      const res = await client.get(`/menus/items?category_id=${selectedCatId}`)
      setItems(res.data)
    }
    fetchItems()
  }, [selectedCatId])

  useEffect(() => {
    localStorage.setItem('local_cart', JSON.stringify(cart))
  }, [cart])

  const addToCart = (item) => {
    setCart(prev => {
      const existing = prev.find(c => c.menu_item_id === item.id)
      if (existing) {
        return prev.map(c => c.menu_item_id === item.id ? { ...c, quantity: c.quantity + 1 } : c)
      }
      return [...prev, { menu_item_id: item.id, menu_name: item.name, unit_price: item.price, quantity: 1 }]
    })
  }

  const updateCartQuantity = (menuItemId, quantity) => {
    if (quantity <= 0) {
      setCart(prev => prev.filter(c => c.menu_item_id !== menuItemId))
    } else {
      setCart(prev => prev.map(c => c.menu_item_id === menuItemId ? { ...c, quantity } : c))
    }
  }

  const clearCart = () => setCart([])

  const cartTotal = cart.reduce((sum, c) => sum + c.unit_price * c.quantity, 0)
  const cartCount = cart.reduce((sum, c) => sum + c.quantity, 0)

  return (
    <div className="min-h-screen bg-slate-900 flex">
      {/* 카테고리 사이드바 */}
      <aside className="w-44 bg-slate-800 border-r border-slate-700 overflow-y-auto shrink-0">
        <div className="p-3 border-b border-slate-700 mb-2">
          <div className="text-center">
            <span className="text-2xl font-black text-amber-400">T{localStorage.getItem('table_number') || '?'}</span>
            <p className="text-xs text-slate-400 mt-0.5">테이블</p>
          </div>
        </div>
        <div className="p-3">
          <h2 className="text-amber-400 font-bold text-sm mb-3">메뉴</h2>
          <nav className="space-y-1">
            {categories.map(cat => (
              <button key={cat.id} onClick={() => setSelectedCatId(cat.id)}
                className={`w-full text-left px-3 py-2 rounded-md text-sm transition-all ${
                  selectedCatId === cat.id
                    ? 'bg-amber-500 text-slate-900 font-semibold'
                    : 'text-slate-300 hover:bg-slate-700'
                }`}>
                {cat.name}
              </button>
            ))}
          </nav>
        </div>
        {/* 하단 네비게이션 */}
        <div className="p-3 border-t border-slate-700 mt-4">
          <button onClick={() => navigate('/customer/orders')}
            className="w-full text-left px-3 py-2 rounded-md text-sm text-slate-400 hover:bg-slate-700">
            주문 내역
          </button>
        </div>
      </aside>

      {/* 메뉴 그리드 */}
      <main className="flex-1 p-4 overflow-y-auto">
        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
          {items.filter(i => i.is_available).map(item => (
            <div key={item.id} data-testid={`menu-item-${item.id}`}
              onClick={() => addToCart(item)}
              className="bg-slate-800 rounded-lg p-3 cursor-pointer border border-slate-700 hover:border-amber-500 transition-all active:scale-95">
              <div className="flex items-center gap-3">
                {item.image_url ? (
                  <img src={item.image_url} alt={item.name}
                    className="w-20 h-20 rounded-lg object-cover shrink-0" />
                ) : (
                  <div className="w-20 h-20 rounded-lg bg-slate-700 flex items-center justify-center shrink-0">
                    <span className="text-slate-500 text-2xl">🍺</span>
                  </div>
                )}
                <div className="min-w-0">
                  <h3 className="text-white font-medium text-sm truncate">{item.name}</h3>
                  {item.description && (
                    <p className="text-slate-400 text-xs mt-0.5 line-clamp-2">{item.description}</p>
                  )}
                  <p className="text-amber-400 font-bold text-sm mt-1">{item.price.toLocaleString()}원</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </main>

      {/* 플로팅 장바구니 버튼 */}
      {cartCount > 0 && (
        <button data-testid="cart-floating-button" onClick={() => setShowCart(true)}
          className="fixed bottom-6 right-6 bg-amber-500 text-slate-900 rounded-full w-16 h-16 flex flex-col items-center justify-center shadow-lg hover:bg-amber-400 z-40 font-bold">
          <span className="text-xs">🛒</span>
          <span className="text-sm">{cartCount}</span>
        </button>
      )}

      {/* 장바구니 오버레이 */}
      {showCart && (
        <CartOverlay
          cart={cart}
          total={cartTotal}
          onUpdateQuantity={updateCartQuantity}
          onClear={clearCart}
          onClose={() => setShowCart(false)}
          onOrderSuccess={() => { clearCart(); setShowCart(false) }}
        />
      )}
    </div>
  )
}
