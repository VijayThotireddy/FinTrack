import { useCallback, useEffect, useState } from 'react'

import api from '../services/api'

import Navbar from '../components/Navbar'
import SummaryCards from '../components/SummaryCards'
import TransactionForm from '../components/TransactionForm'
import TransactionTable from '../components/TransactionTable'
import Budget from '../components/Budget'
import ExpenseChart from '../components/ExpenseChart'

export default function Dashboard() {

  const today = new Date()

  const [month, setMonth] = useState(
    today.getMonth() + 1
  )

  const [year, setYear] = useState(
    today.getFullYear()
  )

  const [username, setUsername] = useState('')
  const [transactions, setTransactions] = useState([])
  const [summary, setSummary] = useState(null)
  const [budget, setBudget] = useState(null)
  const [editing, setEditing] = useState(null)

  const [category, setCategory] = useState('')
  const [type, setType] = useState('')
  const [search, setSearch] = useState('')

  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {

    api.get('profile/')
      .then(res => setUsername(res.data.username))
      .catch(() => setError('Unable to load profile'))

  }, [])

  const loadData = useCallback(async (signal) => {

    setLoading(true)
    setError('')

    try {

      const params = {
        month,
        year
      }

      if (category) params.category = category
      if (type) params.type = type
      if (search) params.search = search

      const [
        transactionResponse,
        summaryResponse,
        budgetResponse
      ] = await Promise.all([

        api.get('transactions/', { params, signal }),

        api.get('summary/', {
          params: { month, year },
          signal
        }),

        api.get('budgets/', {
          params: { month, year },
          signal
        })

      ])

      if (signal?.aborted) return

      setTransactions(transactionResponse.data)

      setSummary(summaryResponse.data)

      setBudget(budgetResponse.data[0] || null)

    } catch (err) {

      if (!signal?.aborted) {
        setError('Unable to load dashboard data')
      }

    } finally {

      if (!signal?.aborted) {
        setLoading(false)
      }
    }

  }, [month, year, category, type, search])

  useEffect(() => {

    const controller = new AbortController()

    loadData(controller.signal)

    return () => controller.abort()

  }, [loadData])

  function handleSaved() {

    setEditing(null)
    loadData()
  }

  async function handleDelete(id) {

    if (!window.confirm('Delete this transaction?')) {
      return
    }

    try {

      await api.delete(`transactions/${id}/`)

      setEditing(null)
      loadData()

    } catch {

      setError('Unable to delete transaction')
    }
  }

  return (

    <>

      <Navbar username={username} />

      <main className="max-w-5xl mx-auto p-4">

        <h1 className="text-2xl font-bold mb-4">
          Expense Dashboard
        </h1>

        <div className="grid grid-cols-2 gap-3 mb-5">

          <div>

            <label>Month</label>

            <select
              value={month}
              onChange={(e) => {
                setMonth(Number(e.target.value))
                setEditing(null)
              }}
            >

              {Array.from({ length: 12 }, (_, i) => (

                <option key={i + 1} value={i + 1}>

                  {new Date(2026, i, 1).toLocaleString(
                    'en',
                    { month: 'long' }
                  )}

                </option>

              ))}

            </select>

          </div>

          <div>

            <label>Year</label>

            <select
              value={year}
              onChange={(e) => {
                setYear(Number(e.target.value))
                setEditing(null)
              }}
            >

              {Array.from({ length: 15 }, (_, i) => (
                today.getFullYear() - 10 + i
              )).map(y => (

                <option key={y} value={y}>
                  {y}
                </option>

              ))}

            </select>

          </div>

        </div>

        {error && (
          <p className="text-red-600 mb-4">{error}</p>
        )}

        {loading && (
          <p className="mb-4">Loading...</p>
        )}

        <SummaryCards summary={summary} />

        <TransactionForm
          key={`${editing?.id || 'new'}-${month}-${year}`}
          editing={editing}
          onSaved={handleSaved}
          onCancel={() => setEditing(null)}
        />

        {summary?.month === month &&
          summary?.year === year && (

          <>

            <Budget
              key={`${month}-${year}-${budget?.monthly_limit}`}
              summary={summary}
              budget={budget}
              month={month}
              year={year}
              onSaved={loadData}
            />

            <ExpenseChart
              breakdown={summary.category_breakdown}
            />

          </>

        )}

        <div className="bg-white border p-4 mb-4">

          <h2 className="font-bold mb-3">
            Filter Transactions
          </h2>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">

            <input
              aria-label="Search transactions"
              placeholder="Search description"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />

            <select
              aria-label="Transaction category"
              value={category}
              onChange={(e) => setCategory(e.target.value)}
            >

              <option value="">All Categories</option>

              {[
                'Salary', 'Freelance', 'Business',
                'Food', 'Rent', 'Travel', 'Shopping',
                'Health', 'Education', 'Entertainment',
                'Utilities', 'Other'
              ].map(c => (

                <option key={c} value={c}>
                  {c}
                </option>

              ))}

            </select>

            <select
              aria-label="Transaction type"
              value={type}
              onChange={(e) => setType(e.target.value)}
            >

              <option value="">All Types</option>
              <option value="income">Income</option>
              <option value="expense">Expense</option>

            </select>

          </div>

        </div>

        <TransactionTable
          transactions={transactions}
          onEdit={(transaction) => {
            setEditing(transaction)
            window.scrollTo({ top: 0 })
          }}
          onDelete={handleDelete}
        />

      </main>

    </>
  )
}