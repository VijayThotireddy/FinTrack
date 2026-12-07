export default function SummaryCards({ summary }) {

  const cards = [
    {
      title: 'Total Income',
      value: summary?.total_income || 0,
      color: 'text-green-700'
    },
    {
      title: 'Total Expenses',
      value: summary?.total_expenses || 0,
      color: 'text-red-600'
    },
    {
      title: 'Remaining Balance',
      value: summary?.balance || 0,
      color: 'text-blue-700'
    }
  ]

  return (

    <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-5">

      {cards.map((card) => (

        <div key={card.title} className="bg-white border p-4">

          <h3>{card.title}</h3>

          <p className={`text-2xl font-bold ${card.color}`}>

            ₹{Number(card.value).toLocaleString('en-IN', {
              minimumFractionDigits: 2,
              maximumFractionDigits: 2
            })}

          </p>

        </div>

      ))}

    </div>
  )
}