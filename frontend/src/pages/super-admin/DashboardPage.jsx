import { useState, useEffect, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../../contexts/AuthContext'
import client from '../../api/client'
import StoreCreateForm from './components/StoreCreateForm'
import StoreTable from './components/StoreTable'
import ConfirmModal from './components/ConfirmModal'

export default function SuperAdminDashboardPage() {
  const [stores, setStores] = useState([])
  const [showCreateForm, setShowCreateForm] = useState(false)
  const [deleteTarget, setDeleteTarget] = useState(null)
  const [isLoading, setIsLoading] = useState(true)
  const { logout } = useAuth()
  const navigate = useNavigate()

  const fetchStores = useCallback(async () => {
    try {
      const res = await client.get('/stores')
      setStores(res.data.stores)
    } catch (err) {
      console.error('매장 목록 조회 실패:', err)
    } finally {
      setIsLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchStores()
  }, [fetchStores])

  const handleCreate = async (data) => {
    await client.post('/stores', data)
    setShowCreateForm(false)
    await fetchStores()
  }

  const handleToggle = async (storeId) => {
    await client.patch(`/stores/${storeId}/toggle`)
    await fetchStores()
  }

  const handleDelete = async () => {
    if (!deleteTarget) return
    await client.delete(`/stores/${deleteTarget.id}`)
    setDeleteTarget(null)
    await fetchStores()
  }

  const handleLogout = () => {
    logout()
    navigate('/super-admin/login')
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-6xl mx-auto px-4 py-3 flex justify-between items-center">
          <h1 className="text-xl font-bold text-gray-800">Super Admin</h1>
          <button
            data-testid="logout-button"
            onClick={handleLogout}
            className="px-4 py-2 text-sm text-gray-600 hover:text-gray-800 hover:bg-gray-100 rounded-md"
          >
            로그아웃
          </button>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 py-6">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-lg font-semibold text-gray-800">
            매장 관리 ({stores.length}개)
          </h2>
          {!showCreateForm && (
            <button
              data-testid="store-add-button"
              onClick={() => setShowCreateForm(true)}
              className="px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 text-sm font-medium"
            >
              + 매장 추가
            </button>
          )}
        </div>

        {showCreateForm && (
          <StoreCreateForm
            onSubmit={handleCreate}
            onCancel={() => setShowCreateForm(false)}
          />
        )}

        <div className="bg-white rounded-lg shadow-sm border">
          {isLoading ? (
            <div className="text-center py-8 text-gray-500">로딩 중...</div>
          ) : (
            <StoreTable
              stores={stores}
              onToggle={handleToggle}
              onDelete={(store) => setDeleteTarget(store)}
            />
          )}
        </div>
      </main>

      {deleteTarget && (
        <ConfirmModal
          title="매장 삭제"
          message={`"${deleteTarget.store_code}" 매장을 삭제하시겠습니까? 이 작업은 되돌릴 수 없습니다.`}
          onConfirm={handleDelete}
          onCancel={() => setDeleteTarget(null)}
        />
      )}
    </div>
  )
}
