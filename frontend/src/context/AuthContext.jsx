import { createContext, useContext, useState } from 'react'
import api from '../services/api'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {

  const [isAuthenticated, setIsAuthenticated] = useState(
    Boolean(sessionStorage.getItem('access'))
  )

  async function login(username, password) {

    const response = await api.post('token/', {
      username,
      password
    })

    sessionStorage.setItem(
      'access',
      response.data.access
    )

    sessionStorage.setItem(
      'refresh',
      response.data.refresh
    )

    setIsAuthenticated(true)
  }

  function logout() {

    sessionStorage.removeItem('access')
    sessionStorage.removeItem('refresh')

    setIsAuthenticated(false)
  }

  return (
    <AuthContext.Provider
      value={{ isAuthenticated, login, logout }}
    >
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  return useContext(AuthContext)
}