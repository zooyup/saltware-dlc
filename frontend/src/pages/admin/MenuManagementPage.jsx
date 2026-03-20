import { useState, useEffect, useCallback } from 'react'
import AdminHeader from './components/AdminHeader'
import client from '../../api/client'

export default function MenuManagementPage() {
  const [categories, setCategories] = useState([])
  const [selectedCatId, setSelectedCatId] = useState(null)
  const [items, setItems] = useState([])
  const [catName, setCatName] = useState('')
  const [editingItem, setEditingItem] = useState(null)
  const [itemForm, setItemForm] = useState({ name: '', price: '', description: '', image_url: '', category_id: null })

  const fetchCategories = useCallback(async () => {
    const res = await client.get('/menus/categories')
    setCategories(res.data)
    if (!selectedCatId && res.data.length > 0) setSelectedCatId(res.data[0].id)
  }, [selectedCatId])

  const fetchItems = useCallback(async () => {
    if (!selectedCatId) return
    const res = await client.get(`/menus/items?category_id=${selectedCatId}`)
    setItems(res.data)
  }, [selectedCatId])

  useEffect(() => { fetchCategories() }, [])
  useEffect(() => { fetchItems() }, [selectedCatId, fetchItems])

  const addCategory = async () => {
    if (!catName.trim()) return
    await client.post('/menus/categories', { name: catName, display_order: categories.length })
    setCatName('')
    fetchCategories()
  }

  const deleteCategory = async (id) => {
    if (!confirm('이 카테고리와 소속 메뉴를 모두 삭제하시겠습니까?')) return
    await client.delete(`/menus/categories/${id}`)
    if (selectedCatId === id) setSelectedCatId(null)
    fetchCategories()
  }

  const openItemForm = (item = null) => {
    if (item) {
      setEditingItem(item)
      setItemForm({ name: item.name, price: String(item.price), description: item.description, image_url: item.image_url, category_id: item.category_id })
    } else {
      setEditingItem(null)
      setItemForm({ name: '', price: '', description: '', image_url: '', category_id: selectedCatId })
    }
  }

  const saveItem = async () => {
    const data = { ...itemForm, price: parseInt(itemForm.price), category_id: itemForm.category_id || selectedCatId }
    if (editingItem) {
      await client.put(`/menus/items/${editingItem.id}`, data)
    } else {
      await client.post('/menus/items', data)
    }
    setEditingItem(null)
    setItemForm({ name: '', price: '', description: '', image_url: '', category_id: null })
    fetchItems()
  }

  const deleteItem = async (id) => {
    if (!confirm('이 메뉴를 삭제하시겠습니까?')) return
    await client.delete(`/menus/items/${id}`)
    fetchItems()
  }

  return (
    <div className="min-h-screen bg-slate-100">
      <AdminHeader />
      <main className="max-w-7xl mx-auto px-4 py-4 flex gap-4">
        {/* 카테고리 사이드바 */}
        <div className="w-56 shrink-0">
          <div className="bg-white rounded-lg p-3 shadow-sm">
            <h3 className="font-semibold text-slate-800 mb-2 text-sm">카테고리</h3>
            <div className="flex gap-1 mb-2">
              <input value={catName} onChange={(e) => setCatName(e.target.value)} placeholder="새 카테고리"
                className="flex-1 px-2 py-1 border rounded text-sm text-gray-900" />
              <button onClick={addCategory} className="px-2 py-1 bg-blue-500 text-white rounded text-xs">추가</button>
            </div>
            <div className="space-y-1">
              {categories.map((cat) => (
                <div key={cat.id} className={`flex justify-between items-center px-2 py-1.5 rounded cursor-pointer text-sm ${
                  selectedCatId === cat.id ? 'bg-slate-700 text-white' : 'hover:bg-slate-100 text-slate-700'
                }`} onClick={() => setSelectedCatId(cat.id)}>
                  <span>{cat.name}</span>
                  <button onClick={(e) => { e.stopPropagation(); deleteCategory(cat.id) }}
                    className="text-xs opacity-50 hover:opacity-100">x</button>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* 메뉴 항목 */}
        <div className="flex-1">
          <div className="bg-white rounded-lg p-4 shadow-sm">
            <div className="flex justify-between items-center mb-3">
              <h3 className="font-semibold text-slate-800">메뉴 항목</h3>
              <button onClick={() => openItemForm()} className="px-3 py-1 bg-blue-500 text-white rounded text-sm">+ 메뉴 추가</button>
            </div>

            {(editingItem !== null || itemForm.name !== '') && (
              <div className="border rounded-lg p-3 mb-3 bg-slate-50">
                <div className="grid grid-cols-2 gap-2 mb-2">
                  <input placeholder="메뉴명" value={itemForm.name} onChange={(e) => setItemForm({...itemForm, name: e.target.value})}
                    className="px-2 py-1.5 border rounded text-sm text-gray-900" />
                  <input placeholder="가격" type="number" value={itemForm.price} onChange={(e) => setItemForm({...itemForm, price: e.target.value})}
                    className="px-2 py-1.5 border rounded text-sm text-gray-900" />
                  <input placeholder="설명" value={itemForm.description} onChange={(e) => setItemForm({...itemForm, description: e.target.value})}
                    className="px-2 py-1.5 border rounded text-sm text-gray-900" />
                  <input placeholder="이미지 URL" value={itemForm.image_url} onChange={(e) => setItemForm({...itemForm, image_url: e.target.value})}
                    className="px-2 py-1.5 border rounded text-sm text-gray-900" />
                </div>
                <div className="flex gap-2">
                  <button onClick={saveItem} className="px-3 py-1 bg-blue-500 text-white rounded text-sm">
                    {editingItem ? '수정' : '생성'}
                  </button>
                  <button onClick={() => { setEditingItem(null); setItemForm({ name: '', price: '', description: '', image_url: '', category_id: null }) }}
                    className="px-3 py-1 bg-gray-200 text-gray-700 rounded text-sm">취소</button>
                </div>
              </div>
            )}

            <div className="space-y-2">
              {items.map((item) => (
                <div key={item.id} className="flex justify-between items-center border rounded p-2">
                  <div className="flex items-center gap-3">
                    {item.image_url && <img src={item.image_url} alt="" className="w-10 h-10 rounded object-cover" />}
                    <div>
                      <div className="font-medium text-sm text-slate-800">{item.name}</div>
                      <div className="text-xs text-slate-500">{item.description}</div>
                    </div>
                  </div>
                  <div className="flex items-center gap-3">
                    <span className="font-semibold text-sm text-slate-800">{item.price.toLocaleString()}원</span>
                    <button onClick={() => openItemForm(item)} className="text-xs text-blue-500 hover:underline">수정</button>
                    <button onClick={() => deleteItem(item.id)} className="text-xs text-red-500 hover:underline">삭제</button>
                  </div>
                </div>
              ))}
              {items.length === 0 && <p className="text-sm text-slate-400 text-center py-4">메뉴를 추가해 주세요</p>}
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}
