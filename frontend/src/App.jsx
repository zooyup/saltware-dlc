import { Routes, Route, Navigate } from 'react-router-dom'
import ProtectedRoute from './components/ProtectedRoute'
import SuperAdminLoginPage from './pages/super-admin/LoginPage'
import SuperAdminDashboardPage from './pages/super-admin/DashboardPage'
import AdminLoginPage from './pages/admin/LoginPage'
import AdminDashboardPage from './pages/admin/DashboardPage'
import MenuManagementPage from './pages/admin/MenuManagementPage'
import TableManagementPage from './pages/admin/TableManagementPage'
import CustomerLoginPage from './pages/customer/LoginPage'
import MenuPage from './pages/customer/MenuPage'
import OrderHistoryPage from './pages/customer/OrderHistoryPage'

function App() {
  return (
    <Routes>
      {/* Super Admin */}
      <Route path="/super-admin/login" element={<SuperAdminLoginPage />} />
      <Route path="/super-admin" element={
        <ProtectedRoute requiredRole="super_admin">
          <SuperAdminDashboardPage />
        </ProtectedRoute>
      } />

      {/* Admin */}
      <Route path="/admin/login" element={<AdminLoginPage />} />
      <Route path="/admin" element={
        <ProtectedRoute requiredRole="admin">
          <AdminDashboardPage />
        </ProtectedRoute>
      } />
      <Route path="/admin/menu" element={
        <ProtectedRoute requiredRole="admin">
          <MenuManagementPage />
        </ProtectedRoute>
      } />
      <Route path="/admin/tables" element={
        <ProtectedRoute requiredRole="admin">
          <TableManagementPage />
        </ProtectedRoute>
      } />

      {/* Customer */}
      <Route path="/customer/login" element={<CustomerLoginPage />} />
      <Route path="/customer" element={
        <ProtectedRoute requiredRole="table">
          <MenuPage />
        </ProtectedRoute>
      } />
      <Route path="/customer/orders" element={
        <ProtectedRoute requiredRole="table">
          <OrderHistoryPage />
        </ProtectedRoute>
      } />

      {/* Default redirect */}
      <Route path="/" element={<Navigate to="/customer/login" />} />
      <Route path="*" element={<Navigate to="/" />} />
    </Routes>
  )
}

export default App
