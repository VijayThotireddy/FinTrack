import axios from 'axios'

const api = axios.create({
  baseURL: '/api/',
  headers: {
    'Content-Type': 'application/json'
  }
})

api.interceptors.request.use((config) => {
  const token = sessionStorage.getItem('access')

  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }

  return config
})

let refreshPromise = null

api.interceptors.response.use(
  (response) => response,

  async (error) => {
    const original = error.config

    if (
      error.response?.status === 401 &&
      original &&
      !original._retry &&
      !original.url?.startsWith('token/') &&
      !original.url?.startsWith('register/')
    ) {
      original._retry = true

      try {
        const refresh = sessionStorage.getItem('refresh')

        if (!refresh) {
          throw new Error('Session expired')
        }

        if (!refreshPromise) {
          refreshPromise = axios.post(
            '/api/token/refresh/',
            { refresh }
          ).then((response) => {
            const access = response.data.access

            sessionStorage.setItem('access', access)

            return access
          }).finally(() => {
            refreshPromise = null
          })
        }

        const access = await refreshPromise

        original.headers.Authorization = `Bearer ${access}`

        return api(original)

      } catch {
        sessionStorage.removeItem('access')
        sessionStorage.removeItem('refresh')

        window.location.href = '/login'
      }
    }

    return Promise.reject(error)
  }
)

export default api