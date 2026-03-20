import axios from 'axios';

const client = axios.create({
  baseURL: '/api/v1',
});

function getCurrentToken() {
  const path = window.location.pathname;
  if (path.startsWith('/super-admin')) return localStorage.getItem('sa_token');
  if (path.startsWith('/admin')) return localStorage.getItem('admin_token');
  if (path.startsWith('/customer')) return localStorage.getItem('table_token');
  return null;
}

function getCurrentTokenKey() {
  const path = window.location.pathname;
  if (path.startsWith('/super-admin')) return 'sa_token';
  if (path.startsWith('/admin')) return 'admin_token';
  if (path.startsWith('/customer')) return 'table_token';
  return null;
}

client.interceptors.request.use((config) => {
  const token = getCurrentToken();
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

client.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      const key = getCurrentTokenKey();
      if (key) localStorage.removeItem(key);
      const path = window.location.pathname;
      if (path.startsWith('/super-admin')) window.location.href = '/super-admin/login';
      else if (path.startsWith('/admin')) window.location.href = '/admin/login';
      else if (path.startsWith('/customer')) window.location.href = '/customer/login';
    }
    return Promise.reject(error);
  }
);

export default client;
