import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api from '../services/api'

export default function Register() {

  const [form, setForm] = useState({
    username: '',
    email: '',
    password: '',
    confirm_password: ''
  })

  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const navigate = useNavigate()

  function handleChange(e) {

    setForm({
      ...form,
      [e.target.name]: e.target.value
    })
  }

  async function handleSubmit(e) {

    e.preventDefault()
    setError('')

    if (form.password !== form.confirm_password) {
      setError('Passwords do not match')
      return
    }

    setLoading(true)

    try {

      await api.post('register/', form)

      alert('Registration successful. Please log in.')

      navigate('/login')

    } catch (err) {

      const data = err.response?.data

      setError(
        data
          ? Object.values(data).flat().join(' ')
          : 'Registration failed'
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="max-w-sm mx-auto mt-12 bg-white border p-6">

      <h1 className="text-2xl font-bold text-center mb-2">
        FinTrack
      </h1>

      <h2 className="text-lg text-center mb-5">
        Register
      </h2>

      {error && (
        <p className="text-red-600 mb-3">{error}</p>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">

        {[
          ['username', 'Username', 'text'],
          ['email', 'Email', 'email'],
          ['password', 'Password', 'password'],
          ['confirm_password', 'Confirm Password', 'password']
        ].map(([name, label, type]) => (

          <div key={name}>

            <label htmlFor={name}>{label}</label>

            <input
              id={name}
              name={name}
              type={type}
              value={form[name]}
              onChange={handleChange}
              required
            />

          </div>
        ))}

        <button
          disabled={loading}
          className="bg-blue-600 text-white p-2 w-full rounded"
        >
          {loading ? 'Registering...' : 'Register'}
        </button>

      </form>

      <p className="text-center text-sm mt-4">

        Already have an account?{' '}

        <Link to="/login" className="text-blue-600">
          Login
        </Link>

      </p>

    </div>
  )
}