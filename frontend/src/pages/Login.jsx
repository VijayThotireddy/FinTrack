import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Login() {

  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const { login } = useAuth()
  const navigate = useNavigate()

  async function handleSubmit(e) {

    e.preventDefault()
    setError('')
    setLoading(true)

    try {

      await login(username, password)

      navigate('/dashboard')

    } catch (err) {

      setError(
        err.response?.data?.detail ||
        'Unable to log in. Check your credentials.'
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="max-w-sm mx-auto mt-20 p-6 bg-white border">

      <h1 className="text-2xl font-bold text-center mb-2">
        FinTrack
      </h1>

      <h2 className="text-lg text-center mb-5">
        Login
      </h2>

      {error && (
        <p className="text-red-600 mb-3">{error}</p>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">

        <div>
          <label htmlFor="username">Username</label>

          <input
            id="username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            autoComplete="username"
            required
          />
        </div>

        <div>
          <label htmlFor="password">Password</label>

          <input
            id="password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            autoComplete="current-password"
            required
          />
        </div>

        <button
          disabled={loading}
          className="bg-blue-600 text-white p-2 w-full rounded"
        >
          {loading ? 'Logging in...' : 'Login'}
        </button>

      </form>

      <p className="mt-4 text-center text-sm">

        Don't have an account?{' '}

        <Link to="/register" className="text-blue-600">
          Register
        </Link>

      </p>

    </div>
  )
}