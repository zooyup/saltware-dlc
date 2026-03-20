import { useState, useEffect, useCallback } from 'react'
import AdminHeader from './components/AdminHeader'
import client from '../../api/client'

export default function TableManagementPage() {
  const [tables, setTables] = useState([])
  const [groups, setGroups] = useState([])
  const [tableNumber, setTableNumber] = useState('')
  const [tablePassword, setTablePassword] = useState('')
  const [selectedForGroup, setSelectedForGroup] = useState([])
  const [masterTableId, setMasterTableId] = useState(null)

  const fetchData = useCallback(async () => {
    const [tablesRes, groupsRes] = await Promise.all([
      client.get('/tables'),
      client.get('/tables/groups'),
    ])
    setTables(tablesRes.data)
    setGroups(groupsRes.data)
  }, [])

  useEffect(() => { fetchData() }, [fetchData])

  const createTable = async (e) => {
    e.preventDefault()
    await client.post('/tables', { table_number: parseInt(tableNumber), password: tablePassword })
    setTableNumber('')
    setTablePassword('')
    fetchData()
  }

  const deleteTable = async (id) => {
    if (!confirm('이 테이블을 삭제하시겠습니까?')) return
    await client.delete(`/tables/${id}`)
    fetchData()
  }

  const completeTable = async (id) => {
    if (!confirm('이 테이블 이용을 완료하시겠습니까?')) return
    await client.post(`/tables/${id}/complete`)
    fetchData()
  }

  const toggleGroupSelect = (tableId) => {
    setSelectedForGroup(prev =>
      prev.includes(tableId) ? prev.filter(id => id !== tableId) : [...prev, tableId]
    )
  }

  const createGroup = async () => {
    if (selectedForGroup.length < 2) return alert('2개 이상 테이블을 선택해 주세요')
    if (!masterTableId) return alert('대표 테이블을 선택해 주세요')
    await client.post('/tables/groups', { table_ids: selectedForGroup, master_table_id: masterTableId })
    setSelectedForGroup([])
    setMasterTableId(null)
    fetchData()
  }

  const completeGroup = async (groupId) => {
    if (!confirm('이 그룹의 모든 테이블 이용을 완료하시겠습니까? (그룹도 자동 해제됩니다)')) return
    await client.post(`/tables/groups/${groupId}/complete`)
    fetchData()
  }

  const deleteGroup = async (groupId) => {
    if (!confirm('이 그룹을 해제하시겠습니까?')) return
    await client.delete(`/tables/groups/${groupId}`)
    fetchData()
  }

  return (
    <div className="min-h-screen bg-slate-100">
      <AdminHeader />
      <main className="max-w-7xl mx-auto px-4 py-4 space-y-4">
        {/* 테이블 추가 */}
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <h3 className="font-semibold text-slate-800 mb-2">테이블 추가</h3>
          <form onSubmit={createTable} className="flex gap-2 items-end">
            <div>
              <label className="text-xs text-slate-500">테이블 번호</label>
              <input type="number" value={tableNumber} onChange={(e) => setTableNumber(e.target.value)}
                className="block w-24 px-2 py-1.5 border rounded text-sm text-gray-900" required min="1" />
            </div>
            <div>
              <label className="text-xs text-slate-500">비밀번호</label>
              <input type="password" value={tablePassword} onChange={(e) => setTablePassword(e.target.value)}
                className="block w-32 px-2 py-1.5 border rounded text-sm text-gray-900" required minLength="4" />
            </div>
            <button type="submit" className="px-3 py-1.5 bg-blue-500 text-white rounded text-sm">추가</button>
          </form>
        </div>

        {/* 테이블 목록 */}
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <h3 className="font-semibold text-slate-800 mb-1">테이블 목록</h3>
          <p className="text-xs text-slate-500 mb-2">그룹에 속하지 않은 테이블을 클릭하여 그룹을 만들 수 있습니다</p>
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-2">
            {tables.map((table) => {
              const isSelected = selectedForGroup.includes(table.id)
              const group = groups.find(g => g.table_ids.includes(table.id))
              return (
                <div key={table.id}
                  className={`border-2 rounded-lg p-3 text-center cursor-pointer transition-all ${
                    isSelected ? 'border-blue-500 bg-blue-50' :
                    group ? 'border-purple-300 bg-purple-50' : 'border-gray-200 hover:border-gray-400'
                  }`}
                  onClick={() => !table.group_id && toggleGroupSelect(table.id)}>
                  <div className="font-bold text-lg text-slate-800">T{table.table_number}</div>
                  <div className="text-xs text-slate-500">{table.total_amount.toLocaleString()}원</div>
                  {group && <div className="text-xs text-purple-600 mt-1">그룹 {group.id}</div>}
                  <div className="flex gap-1 mt-2 justify-center">
                    {table.active_session_id && (
                      <button onClick={(e) => { e.stopPropagation(); completeTable(table.id) }}
                        className="px-2 py-0.5 text-xs bg-orange-500 text-white rounded">완료</button>
                    )}
                    <button onClick={(e) => { e.stopPropagation(); deleteTable(table.id) }}
                      className="px-2 py-0.5 text-xs bg-red-500 text-white rounded">삭제</button>
                  </div>
                </div>
              )
            })}
          </div>
        </div>

        {/* 그룹 관리 */}
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <h3 className="font-semibold text-slate-800 mb-2">그룹 관리</h3>
          {selectedForGroup.length > 0 && (
            <div className="mb-3 p-3 bg-blue-50 rounded-lg">
              <p className="text-sm text-slate-700 mb-2">
                선택된 테이블: {selectedForGroup.map(id => {
                  const t = tables.find(t => t.id === id)
                  return `T${t?.table_number}`
                }).join(', ')}
              </p>
              <div className="flex items-center gap-2">
                <select value={masterTableId || ''} onChange={(e) => setMasterTableId(parseInt(e.target.value))}
                  className="px-2 py-1 border rounded text-sm text-gray-900">
                  <option value="">대표 테이블 선택</option>
                  {selectedForGroup.map(id => {
                    const t = tables.find(t => t.id === id)
                    return <option key={id} value={id}>T{t?.table_number}</option>
                  })}
                </select>
                <button onClick={createGroup} className="px-3 py-1 bg-purple-500 text-white rounded text-sm">그룹 생성</button>
                <button onClick={() => { setSelectedForGroup([]); setMasterTableId(null) }}
                  className="px-3 py-1 bg-gray-200 text-gray-700 rounded text-sm">취소</button>
              </div>
            </div>
          )}
          <div className="space-y-2">
            {groups.map((group) => {
              const groupTotal = group.table_ids.reduce((sum, id) => {
                const t = tables.find(t => t.id === id)
                return sum + (t?.total_amount || 0)
              }, 0)
              return (
                <div key={group.id} className="border rounded-lg p-3">
                  <div className="flex justify-between items-center">
                    <div className="text-sm text-slate-700">
                      <span className="font-medium">그룹 {group.id}</span>
                      <span className="text-slate-500 ml-2">
                        {group.table_ids.map(id => {
                          const t = tables.find(t => t.id === id)
                          return `T${t?.table_number}`
                        }).join(' + ')}
                      </span>
                      <span className="text-purple-600 ml-2">(대표: T{tables.find(t => t.id === group.master_table_id)?.table_number})</span>
                    </div>
                    <div className="flex gap-1">
                      <button onClick={() => completeGroup(group.id)}
                        className="px-2 py-1 text-xs bg-orange-500 text-white rounded">그룹 완료</button>
                      <button onClick={() => deleteGroup(group.id)}
                        className="px-2 py-1 text-xs bg-red-500 text-white rounded">해제</button>
                    </div>
                  </div>
                  <div className="mt-2 flex justify-between items-center text-xs">
                    <div className="flex gap-3 text-slate-500">
                      {group.table_ids.map(id => {
                        const t = tables.find(t => t.id === id)
                        return (
                          <span key={id}>T{t?.table_number}: {(t?.total_amount || 0).toLocaleString()}원</span>
                        )
                      })}
                    </div>
                    <span className="font-bold text-purple-700 text-sm">
                      합계: {groupTotal.toLocaleString()}원
                    </span>
                  </div>
                </div>
              )
            })}
            {groups.length === 0 && <p className="text-sm text-slate-400">그룹이 없습니다</p>}
          </div>
        </div>
      </main>
    </div>
  )
}
