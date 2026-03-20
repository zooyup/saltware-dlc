import { NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../../../contexts/AuthContext'

export default function AdminHeader() {
  const { logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/admin/login')
  }

  const linkClass = ({ isActive }) =>
    `px-3 py-2 text-sm rounded-md ${isActive ? 'bg-slate-700 text-white' : 'text-slate-600 hover:bg-slate-200'}`

  return (
    <header className="bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-4 py-2 flex justify-between items-center">
        <nav className="flex gap-1">
          <NavLink to="/admin" end className={linkClass}>대시보드</NavLink>
          <NavLink to="/admin/menu" className={linkClass}>메뉴 관리</NavLink>
          <NavLink to="/admin/tables" className={linkClass}>테이블 관리</NavLink>
        </nav>
        <button data-testid="admin-logout-button" onClick={handleLogout}
          className="px-3 py-2 text-sm text-slate-500 hover:text-slate-700">
          로그아웃
        </button>
      </div>
    </header>
  )
}
