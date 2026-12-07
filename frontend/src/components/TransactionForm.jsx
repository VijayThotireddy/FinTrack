import { useState } from 'react'
import api from '../services/api'

const categories = [
  'Salary',
  'Freelance',
  'Business',
  'Food',
  'Rent',
  'Travel',
  'Shopping',
  'Health',
  'Education',
  'Entertainment',
  'Utilities',
  'Other'
]

function initialForm(transaction) {

  return {
    description: transaction?.description || '',
    amount: transaction?.amount || '',
    type: transaction?.type || 'expense',
    category: transaction?.category || 'Food',
    date: transaction?.date ||
      new Date().toLocaleDateString('en-CA')
  }
}

export default function TransactionForm({
  editing,
  onSaved,
  onCancel
}) {

  const [form, setForm] = useState(initialForm(editing))
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  function handleChange(e) {

    setForm({
      ...form,
      [e.target.name]: e.target.value
    })
  }

  async function handleSubmit(e) {

    e.preventDefault()
    setError('')
    setLoading(true)

    try {

      if (editing) {

        await api.put(
          `transactions/${editing.id}/`,
          form
        )

      } else {

        await api.post('transactions/', form)
      }

      setForm(initialForm(null))
      onSaved()

    } catch (err) {

      setError(
        err.response?.data
          ? Object.values(err.response.data).flat().join(' ')
          : 'Unable to save transaction'
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="bg-white border p-4 mb-5">

      <h2 className="text-lg font-bold mb-4">

        {editing ? 'Edit Transaction' : 'Add Transaction'}

      </h2>

      {error && (
        <p className="text-red-600 mb-3">{error}</p>
      )}

      <form onSubmit={handleSubmit} className="space-y-3">

        <div>

          <label>Description</label>

          <input
            name="description"
            value={form.description}
            onChange={handleChange}
            required
          />

        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">

          <div>

            <label>Amount</label>

            <input
              name="amount"
              type="number"
              step="0.01"
              min="0.01"
              value={form.amount}
              onChange={handleChange}
              required
            />

          </div>

          <div>

            <label>Type</label>

            <select
              name="type"
              value={form.type}
              onChange={handleChange}
            >
              <option value="income">Income</option>
              <option value="expense">Expense</option>
            </select>

          </div>

          <div>

            <label>Category</label>

            <select
              name="category"
              value={form.category}
              onChange={handleChange}
            >

              {categories.map(category => (
                <option key={category}>
                  {category}
                </option>
              ))}

            </select>

          </div>

          <div>

            <label>Date</label>

            <input
              type="date"
              name="date"
              value={form.date}
              onChange={handleChange}
              required
            />

          </div>

        </div>

        <button
          disabled={loading}
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >

          {loading
            ? 'Saving...'
            : editing
              ? 'Update Transaction'
              : 'Add Transaction'}

        </button>

        {editing && (

          <button
            type="button"
            onClick={onCancel}
            className="ml-3 bg-gray-500 text-white px-4 py-2 rounded"
          >
            Cancel
          </button>

        )}

      </form>

    </div>
  )
}