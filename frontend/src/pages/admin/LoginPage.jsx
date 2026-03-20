import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../../contexts/AuthContext'
import client from '../../api/client'

export default function AdminLoginPage() {
  const [storeCode, setStoreCode] = useState('')
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const { login } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    setIsLoading(true)
    try {
      const res = await client.post('/auth/admin/login', {
        store_code: storeCode, username, password,
      })
      login(res.data.access_token, 'admin')
      navigate('/admin')
    } catch (err) {
      setError(err.response?.data?.detail || '로그인에 실패했습니다')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-100">
      <div className="bg-white p-8 rounded-lg shadow-md w-full max-w-md">
        <h1 className="text-2xl font-bold text-center mb-6 text-gray-800">매장 관리자 로그인</h1>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">매장 코드</label>
            <input data-testid="admin-login-store-input" type="text" value={storeCode}
              onChange={(e) => setStoreCode(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md text-gray-900" required />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">사용자명</label>
            <input data-testid="admin-login-username-input" type="text" value={username}
              onChange={(e) => setUsername(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md text-gray-900" required />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">비밀번호</label>
            <input data-testid="admin-login-password-input" type="password" value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md text-gray-900" required />
          </div>
          {error && <div className="text-red-500 text-sm text-center">{error}</div>}
          <button data-testid="admin-login-submit" type="submit" disabled={isLoading}
            className="w-full py-2 px-4 bg-slate-700 text-white rounded-md hover:bg-slate-800 disabled:opacity-50 font-medium">
            {isLoading ? '로그인 중...' : '로그인'}
          </button>
        </form>
      </div>
    </div>
  )
}
