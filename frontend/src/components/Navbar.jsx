import { useAuth } from '../context/AuthContext'
import { useNavigate } from 'react-router-dom'

export default function Navbar({ username }) {

  const { logout } = useAuth()
  const navigate = useNavigate()

  function handleLogout() {

    logout()

    navigate('/login')
  }

  return (

    <nav className="bg-blue-700 text-white p-4 flex items-center justify-between">

      <h1 className="text-xl font-bold">
        FinTrack
      </h1>

      <div className="flex items-center gap-4">

        <span>{username}</span>

        <button
          onClick={handleLogout}
          className="bg-red-600 px-3 py-1 rounded"
        >
          Logout
        </button>

      </div>

    </nav>
  )
}