import { createContext, useContext, useState, useCallback, useMemo } from 'react';
import { useLocation } from 'react-router-dom';

const AuthContext = createContext(null);

// 경로에 따라 다른 토큰 키 사용
function getTokenKey(pathname) {
  if (pathname.startsWith('/super-admin')) return 'sa_token';
  if (pathname.startsWith('/admin')) return 'admin_token';
  if (pathname.startsWith('/customer')) return 'table_token';
  return 'token';
}

function getRoleKey(pathname) {
  if (pathname.startsWith('/super-admin')) return 'sa_role';
  if (pathname.startsWith('/admin')) return 'admin_role';
  if (pathname.startsWith('/customer')) return 'table_role';
  return 'role';
}

export function AuthProvider({ children }) {
  const location = useLocation();
  const tokenKey = getTokenKey(location.pathname);
  const roleKey = getRoleKey(location.pathname);

  const [tokenMap, setTokenMap] = useState({
    sa_token: localStorage.getItem('sa_token'),
    admin_token: localStorage.getItem('admin_token'),
    table_token: localStorage.getItem('table_token'),
  });
  const [roleMap, setRoleMap] = useState({
    sa_role: localStorage.getItem('sa_role'),
    admin_role: localStorage.getItem('admin_role'),
    table_role: localStorage.getItem('table_role'),
  });

  const token = tokenMap[tokenKey];
  const role = roleMap[roleKey];

  const login = useCallback((newToken, newRole) => {
    const tk = getTokenKey(location.pathname);
    const rk = getRoleKey(location.pathname);
    localStorage.setItem(tk, newToken);
    localStorage.setItem(rk, newRole);
    setTokenMap(prev => ({ ...prev, [tk]: newToken }));
    setRoleMap(prev => ({ ...prev, [rk]: newRole }));
  }, [location.pathname]);

  const logout = useCallback(() => {
    const tk = getTokenKey(location.pathname);
    const rk = getRoleKey(location.pathname);
    localStorage.removeItem(tk);
    localStorage.removeItem(rk);
    setTokenMap(prev => ({ ...prev, [tk]: null }));
    setRoleMap(prev => ({ ...prev, [rk]: null }));
  }, [location.pathname]);

  const isAuthenticated = !!token;

  const value = useMemo(() => ({
    token, role, isAuthenticated, login, logout, tokenKey,
  }), [token, role, isAuthenticated, login, logout, tokenKey]);

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}
