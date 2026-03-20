import { useState } from 'react'

export default function StoreCreateForm({ onSubmit, onCancel }) {
  const [storeCode, setStoreCode] = useState('')
  const [adminUsername, setAdminUsername] = useState('')
  const [adminPassword, setAdminPassword] = useState('')
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)

    if (!/^[a-z0-9-]+$/.test(storeCode)) {
      setError('매장 코드는 영문 소문자, 숫자, 하이픈만 사용 가능합니다')
      return
    }

    try {
      await onSubmit({ store_code: storeCode, admin_username: adminUsername, admin_password: adminPassword })
      setStoreCode('')
      setAdminUsername('')
      setAdminPassword('')
    } catch (err) {
      setError(err.response?.data?.detail || '매장 생성에 실패했습니다')
    }
  }

  return (
    <div className="bg-gray-50 p-4 rounded-lg border border-gray-200 mb-6">
      <h2 className="text-lg font-semibold text-gray-800 mb-3">새 매장 추가</h2>
      <form onSubmit={handleSubmit} className="grid grid-cols-1 md:grid-cols-4 gap-3 items-end">
        <div>
          <label className="block text-sm font-medium text-gray-600 mb-1">매장 코드</label>
          <input
            data-testid="store-create-code-input"
            type="text"
            value={storeCode}
            onChange={(e) => setStoreCode(e.target.value)}
            placeholder="my-store"
            className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm text-gray-900"
            required
            minLength={2}
            maxLength={50}
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-600 mb-1">관리자 아이디</label>
          <input
            data-testid="store-create-username-input"
            type="text"
            value={adminUsername}
            onChange={(e) => setAdminUsername(e.target.value)}
            placeholder="admin"
            className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm text-gray-900"
            required
            minLength={2}
            maxLength={50}
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-600 mb-1">관리자 비밀번호</label>
          <input
            data-testid="store-create-password-input"
            type="password"
            value={adminPassword}
            onChange={(e) => setAdminPassword(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm text-gray-900"
            required
            minLength={4}
          />
        </div>
        <div className="flex gap-2">
          <button
            data-testid="store-create-submit-button"
            type="submit"
            className="px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 text-sm font-medium"
          >
            생성
          </button>
          <button
            type="button"
            onClick={onCancel}
            className="px-4 py-2 bg-gray-300 text-gray-700 rounded-md hover:bg-gray-400 text-sm font-medium"
          >
            취소
          </button>
        </div>
      </form>
      {error && <p className="text-red-500 text-sm mt-2">{error}</p>}
    </div>
  )
}
