export default function StoreTable({ stores, onToggle, onDelete }) {
  if (stores.length === 0) {
    return (
      <div className="text-center py-8 text-gray-500">
        등록된 매장이 없습니다. 새 매장을 추가해 주세요.
      </div>
    )
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm text-left">
        <thead className="text-xs text-gray-600 uppercase bg-gray-50 border-b">
          <tr>
            <th className="px-4 py-3">매장 코드</th>
            <th className="px-4 py-3">관리자</th>
            <th className="px-4 py-3">상태</th>
            <th className="px-4 py-3">생성일</th>
            <th className="px-4 py-3 text-right">관리</th>
          </tr>
        </thead>
        <tbody>
          {stores.map((store) => (
            <tr key={store.id} className="border-b hover:bg-gray-50">
              <td className="px-4 py-3 font-medium text-gray-900">
                {store.store_code}
              </td>
              <td className="px-4 py-3 text-gray-600">
                {store.admin_username || '-'}
              </td>
              <td className="px-4 py-3">
                <span className={`inline-block px-2 py-1 rounded-full text-xs font-medium ${
                  store.is_active
                    ? 'bg-green-100 text-green-700'
                    : 'bg-gray-100 text-gray-500'
                }`}>
                  {store.is_active ? '활성' : '비활성'}
                </span>
              </td>
              <td className="px-4 py-3 text-gray-600">
                {new Date(store.created_at).toLocaleDateString('ko-KR')}
              </td>
              <td className="px-4 py-3 text-right">
                <button
                  data-testid={`store-toggle-${store.id}`}
                  onClick={() => onToggle(store.id)}
                  className={`px-3 py-1 rounded text-xs font-medium mr-2 ${
                    store.is_active
                      ? 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                      : 'bg-green-500 text-white hover:bg-green-600'
                  }`}
                >
                  {store.is_active ? '비활성화' : '활성화'}
                </button>
                <button
                  data-testid={`store-delete-${store.id}`}
                  onClick={() => onDelete(store)}
                  className="px-3 py-1 rounded text-xs font-medium bg-red-500 text-white hover:bg-red-600"
                >
                  삭제
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
