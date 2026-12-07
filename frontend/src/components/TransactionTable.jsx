export default function TransactionTable({
  transactions,
  onEdit,
  onDelete
}) {

  return (

    <div className="bg-white border p-4">

      <h2 className="text-lg font-bold mb-4">
        Transaction History
      </h2>

      {transactions.length === 0 ? (

        <p>No transactions found.</p>

      ) : (

        <div className="overflow-x-auto">

          <table className="w-full border-collapse text-sm">

            <thead>

              <tr>
                <th>Description</th>
                <th>Amount</th>
                <th>Type</th>
                <th>Category</th>
                <th>Date</th>
                <th>Actions</th>
              </tr>

            </thead>

            <tbody>

              {transactions.map((transaction) => (

                <tr key={transaction.id}>

                  <td>{transaction.description}</td>

                  <td className={
                    transaction.type === 'income'
                      ? 'text-green-700'
                      : 'text-red-600'
                  }>

                    {transaction.type === 'income' ? '+' : '-'}

                    ₹{transaction.amount}

                  </td>

                  <td>{transaction.type}</td>
                  <td>{transaction.category}</td>
                  <td>{transaction.date}</td>

                  <td>

                    <div className="flex gap-2">

                      <button
                        onClick={() => onEdit(transaction)}
                        className="bg-blue-600 text-white px-2 py-1 rounded"
                      >
                        Edit
                      </button>

                      <button
                        onClick={() => onDelete(transaction.id)}
                        className="bg-red-600 text-white px-2 py-1 rounded"
                      >
                        Delete
                      </button>

                    </div>

                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      )}

    </div>
  )
}