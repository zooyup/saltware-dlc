import { useState, useEffect, useCallback } from 'react'
import AdminHeader from './components/AdminHeader'
import client from '../../api/client'
import useSSE from '../../hooks/useSSE'

export default function AdminDashboardPage() {
  const [tables, setTables] = useState([])
  const [groups, setGroups] = useState([])
  const [orders, setOrders] = useState([])
  const [selectedTableId, setSelectedTableId] = useState(null)
  const [highlightOrderId, setHighlightOrderId] = useState(null)

  const fetchData = useCallback(async () => {
    const [tablesRes, ordersRes, groupsRes] = await Promise.all([
      client.get('/tables'),
      client.get('/orders/admin'),
      client.get('/tables/groups'),
    ])
    setTables(tablesRes.data)
    setOrders(ordersRes.data)
    setGroups(groupsRes.data)
  }, [])

  useEffect(() => { fetchData() }, [fetchData])

  const handleSSE = useCallback((eventType, data) => {
    if (eventType === 'order:new') {
      setOrders(prev => [data, ...prev])
      setHighlightOrderId(data.id)
      setTimeout(() => setHighlightOrderId(null), 3000)
      fetchData()
    } else if (eventType === 'order:status') {
      setOrders(prev => prev.map(o => o.id === data.id ? data : o))
    } else if (eventType === 'order:deleted') {
      setOrders(prev => prev.filter(o => o.id !== data.order_id))
      fetchData()
    } else if (eventType === 'table:completed') {
      fetchData()
    }
  }, [fetchData])

  useSSE(handleSSE)

  const updateStatus = async (orderId, newStatus) => {
    await client.patch(`/orders/${orderId}/status`, { status: newStatus })
  }

  const deleteOrder = async (orderId) => {
    if (!confirm('이 주문을 삭제하시겠습니까?')) return
    await client.delete(`/orders/${orderId}`)
  }

  const completeTable = async (tableId) => {
    if (!confirm('이 테이블 이용을 완료하시겠습니까?')) return
    await client.post(`/tables/${tableId}/complete`)
    fetchData()
  }

  const getTableOrders = (tableId) => orders.filter(o => o.table_id === tableId)
  const getTableTotal = (tableId) => getTableOrders(tableId).reduce((sum, o) => sum + o.total_amount, 0)

  const completeGroup = async (groupId) => {
    if (!confirm('이 그룹의 모든 테이블 이용을 완료하시겠습니까?')) return
    await client.post(`/tables/groups/${groupId}/complete`)
    setSelectedTableId(null)
    fetchData()
  }

  const selectedOrders = selectedTableId ? getTableOrders(selectedTableId) : []
  const selectedTable = tables.find(t => t.id === selectedTableId)
  const selectedGroup = selectedTable?.group_id ? groups.find(g => g.table_ids?.includes(selectedTableId)) : null

  return (
    <div className="min-h-screen bg-slate-100">
      <AdminHeader />
      <main className="max-w-7xl mx-auto px-4 py-4">
        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-3">
          {tables.map((table) => {
            const tableOrders = getTableOrders(table.id)
            const total = getTableTotal(table.id)
            const hasNewOrder = tableOrders.some(o => o.id === highlightOrderId)
            const group = groups.find(g => g.table_ids?.includes(table.id))
            const groupTotal = group ? group.table_ids.reduce((sum, tid) => sum + getTableTotal(tid), 0) : 0
            return (
              <div key={table.id}
                onClick={() => setSelectedTableId(table.id)}
                className={`bg-white rounded-lg p-3 cursor-pointer border-2 transition-all hover:shadow-md ${
                  hasNewOrder ? 'border-yellow-400 animate-pulse' :
                  selectedTableId === table.id ? 'border-blue-500' :
                  group ? 'border-purple-300' : 'border-transparent'
                }`}>
                <div className="flex justify-between items-center mb-1">
                  <div className="flex items-center gap-1">
                    <span className="font-bold text-slate-800">T{table.table_number}</span>
                    {group && <span className="text-xs text-purple-500">G{group.id}</span>}
                  </div>
                  <span className="text-blue-600 font-semibold text-sm">{total.toLocaleString()}원</span>
                </div>
                {group && (
                  <div className="text-xs text-purple-600 mb-1 font-medium">
                    그룹 합계: {groupTotal.toLocaleString()}원
                  </div>
                )}
                <div className="space-y-1">
                  {tableOrders.slice(0, 3).map((order) => (
                    <div key={order.id} className="text-xs text-slate-500 flex justify-between">
                      <span>{order.order_number}</span>
                      <span className={`px-1 rounded ${
                        order.status === 'pending' ? 'bg-yellow-100 text-yellow-700' :
                        order.status === 'preparing' ? 'bg-blue-100 text-blue-700' :
                        'bg-green-100 text-green-700'
                      }`}>{order.status === 'pending' ? '대기' : order.status === 'preparing' ? '준비중' : '완료'}</span>
                    </div>
                  ))}
                  {tableOrders.length === 0 && <p className="text-xs text-slate-400">주문 없음</p>}
                </div>
              </div>
            )
          })}
        </div>

        {selectedTableId && (
          <div className="mt-4 bg-white rounded-lg p-4 shadow-sm">
            <div className="flex justify-between items-center mb-3">
              <div>
                <h2 className="font-bold text-lg text-slate-800">
                  테이블 {selectedTable?.table_number} 상세
                  {selectedGroup && <span className="ml-2 text-sm text-purple-600 font-normal">(그룹 {selectedGroup.id})</span>}
                </h2>
              </div>
              <div className="flex gap-2">
                {selectedGroup && (
                  <button onClick={() => completeGroup(selectedGroup.id)}
                    className="px-3 py-1 text-sm bg-purple-500 text-white rounded hover:bg-purple-600">그룹 완료</button>
                )}
                <button onClick={() => completeTable(selectedTableId)}
                  className="px-3 py-1 text-sm bg-orange-500 text-white rounded hover:bg-orange-600">이용 완료</button>
                <button onClick={() => setSelectedTableId(null)}
                  className="px-3 py-1 text-sm bg-gray-200 text-gray-700 rounded hover:bg-gray-300">닫기</button>
              </div>
            </div>
            {selectedOrders.length === 0 ? (
              <p className="text-slate-400 text-sm">주문이 없습니다</p>
            ) : (
              <div className="space-y-2">
                {selectedOrders.map((order) => (
                  <div key={order.id} className="border rounded-lg p-3">
                    <div className="flex justify-between items-center mb-2">
                      <div className="flex items-center gap-2">
                        <span className="font-medium text-slate-800">{order.order_number}</span>
                        <span className={`px-2 py-0.5 text-xs rounded ${
                          order.status === 'pending' ? 'bg-yellow-100 text-yellow-700' :
                          order.status === 'preparing' ? 'bg-blue-100 text-blue-700' :
                          'bg-green-100 text-green-700'
                        }`}>{order.status === 'pending' ? '대기중' : order.status === 'preparing' ? '준비중' : '완료'}</span>
                      </div>
                      <span className="font-semibold text-slate-800">{order.total_amount.toLocaleString()}원</span>
                    </div>
                    <div className="text-sm text-slate-600 mb-2">
                      {order.items?.map((item, i) => (
                        <span key={i}>{item.menu_name} x{item.quantity}{i < order.items.length - 1 ? ', ' : ''}</span>
                      ))}
                    </div>
                    <div className="flex gap-2">
                      {order.status === 'pending' && (
                        <button onClick={() => updateStatus(order.id, 'preparing')}
                          className="px-3 py-1 text-xs bg-blue-500 text-white rounded hover:bg-blue-600">준비 시작</button>
                      )}
                      {order.status === 'preparing' && (
                        <button onClick={() => updateStatus(order.id, 'completed')}
                          className="px-3 py-1 text-xs bg-green-500 text-white rounded hover:bg-green-600">완료</button>
                      )}
                      <button onClick={() => deleteOrder(order.id)}
                        className="px-3 py-1 text-xs bg-red-500 text-white rounded hover:bg-red-600">삭제</button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  )
}
