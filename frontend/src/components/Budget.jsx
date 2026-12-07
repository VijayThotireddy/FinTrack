import { useState } from 'react'
import api from '../services/api'

export default function Budget({
  summary,
  budget,
  month,
  year,
  onSaved
}) {

  const [limit, setLimit] = useState(
    budget?.monthly_limit || ''
  )

  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const utilization = Number(
    summary?.budget_utilization || 0
  )

  async function handleSubmit(e) {

    e.preventDefault()
    setError('')
    setLoading(true)

    try {

      if (budget) {

        await api.patch(`budgets/${budget.id}/`, {
          monthly_limit: limit
        })

      } else {

        await api.post('budgets/', {
          monthly_limit: limit,
          month,
          year
        })

      }

      onSaved()

    } catch (err) {

      setError(
        err.response?.data
          ? Object.values(err.response.data).flat().join(' ')
          : 'Unable to save budget'
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="bg-white border p-4 mb-5">

      <h2 className="text-lg font-bold mb-3">
        Monthly Budget
      </h2>

      {error && (
        <p className="text-red-600 mb-3">{error}</p>
      )}

      <form
        onSubmit={handleSubmit}
        className="flex flex-wrap gap-2"
      >

        <input
          aria-label="Monthly budget amount"
          type="number"
          min="0.01"
          step="0.01"
          placeholder="Enter monthly budget"
          value={limit}
          onChange={(e) => setLimit(e.target.value)}
          required
          className="flex-1 min-w-36"
        />

        <button
          disabled={loading}
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >

          {budget ? 'Update Budget' : 'Set Budget'}

        </button>

      </form>

      {summary?.monthly_budget !== null && summary && (

        <div className="mt-4">

          <p>Budget: ₹{summary.monthly_budget}</p>

          <p>Spent: ₹{summary.total_expenses}</p>

          <p>Remaining: ₹{summary.remaining_budget}</p>

          <div className="bg-gray-200 h-4 mt-3 rounded overflow-hidden">

            <div
              className={`h-full ${
                summary.is_over_budget
                  ? 'bg-red-600'
                  : 'bg-green-600'
              }`}
              style={{
                width: `${Math.min(utilization, 100)}%`
              }}
            />

          </div>

          <p className="text-sm mt-2">
            {utilization}% of budget used
          </p>

          {summary.is_over_budget && (

            <p className="text-red-600 mt-2">
              Warning: Monthly budget exceeded!
            </p>

          )}

        </div>

      )}

    </div>
  )
}