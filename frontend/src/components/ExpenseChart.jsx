import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts'

const colors = [
  '#2563eb',
  '#16a34a',
  '#dc2626',
  '#eab308',
  '#9333ea',
  '#f97316'
]

export default function ExpenseChart({ breakdown }) {

  const data = (breakdown || []).map(item => ({
    name: item.category,
    value: Number(item.total)
  }))

  return (

    <div className="bg-white border p-4 mb-5">

      <h2 className="text-lg font-bold mb-3">
        Category-wise Expenses
      </h2>

      {data.length === 0 ? (

        <p>No expenses for the selected month.</p>

      ) : (

        <ResponsiveContainer width="100%" height={260}>

          <PieChart>

            <Pie
              data={data}
              dataKey="value"
              nameKey="name"
              outerRadius={85}
            >

              {data.map((item, index) => (

                <Cell
                  key={item.name}
                  fill={colors[index % colors.length]}
                />

              ))}

            </Pie>

            <Tooltip />
            <Legend />

          </PieChart>

        </ResponsiveContainer>

      )}

    </div>
  )
}