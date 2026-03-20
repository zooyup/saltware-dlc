import { Navigate, useLocation } from 'react-router-dom';

function getToken(pathname) {
  if (pathname.startsWith('/super-admin')) return localStorage.getItem('sa_token');
  if (pathname.startsWith('/admin')) return localStorage.getItem('admin_token');
  if (pathname.startsWith('/customer')) return localStorage.getItem('table_token');
  return null;
}

export default function ProtectedRoute({ children, requiredRole }) {
  const location = useLocation();
  const token = getToken(location.pathname);

  if (!token) {
    if (requiredRole === 'super_admin') return <Navigate to="/super-admin/login" />;
    if (requiredRole === 'admin') return <Navigate to="/admin/login" />;
    if (requiredRole === 'table') return <Navigate to="/customer/login" />;
    return <Navigate to="/" />;
  }

  return children;
}
