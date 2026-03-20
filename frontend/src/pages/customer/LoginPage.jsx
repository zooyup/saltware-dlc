import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../../contexts/AuthContext'
import client from '../../api/client'

export default function CustomerLoginPage() {
  const [storeCode, setStoreCode] = useState(() => localStorage.getItem('table_store_code') || '')
  const [tableNumber, setTableNumber] = useState(() => localStorage.getItem('table_number') || '')
  const [password, setPassword] = useState(() => localStorage.getItem('table_password') || '')
  const [error, setError] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const { login, isAuthenticated } = useAuth()
  const navigate = useNavigate()

  useEffect(() => {
    if (isAuthenticated) {
      navigate('/customer')
    }
  }, [isAuthenticated, navigate])

  // Auto-login on mount
  useEffect(() => {
    const sc = localStorage.getItem('table_store_code')
    const tn = localStorage.getItem('table_number')
    const pw = localStorage.getItem('table_password')
    if (sc && tn && pw && !localStorage.getItem('table_token')) {
      doLogin(sc, parseInt(tn), pw, true)
    }
  }, [])

  const doLogin = async (sc, tn, pw, silent = false) => {
    if (!silent) setIsLoading(true)
    try {
      const res = await client.post('/auth/table/login', {
        store_code: sc, table_number: tn, password: pw,
      })
      localStorage.setItem('table_store_code', sc)
      localStorage.setItem('table_number', String(tn))
      localStorage.setItem('table_password', pw)
      login(res.data.access_token, 'table')
      navigate('/customer')
    } catch (err) {
      if (!silent) setError(err.response?.data?.detail || '로그인에 실패했습니다')
    } finally {
      if (!silent) setIsLoading(false)
    }
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    setError(null)
    doLogin(storeCode, parseInt(tableNumber), password)
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-900">
      <div className="bg-slate-800 p-8 rounded-xl shadow-2xl w-full max-w-md border border-slate-700">
        <h1 className="text-2xl font-bold text-center mb-6 text-amber-400">테이블 설정</h1>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1">매장 코드</label>
            <input data-testid="table-login-store" type="text" value={storeCode}
              onChange={(e) => setStoreCode(e.target.value)}
              className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md text-white placeholder-slate-400" required />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1">테이블 번호</label>
            <input data-testid="table-login-number" type="number" value={tableNumber}
              onChange={(e) => setTableNumber(e.target.value)}
              className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md text-white placeholder-slate-400" required min="1" />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1">비밀번호</label>
            <input data-testid="table-login-password" type="password" value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md text-white placeholder-slate-400" required />
          </div>
          {error && <div className="text-red-400 text-sm text-center">{error}</div>}
          <button data-testid="table-login-submit" type="submit" disabled={isLoading}
            className="w-full py-3 bg-amber-500 text-slate-900 rounded-md hover:bg-amber-400 disabled:opacity-50 font-bold text-lg">
            {isLoading ? '연결 중...' : '시작하기'}
          </button>
        </form>
      </div>
    </div>
  )
}
