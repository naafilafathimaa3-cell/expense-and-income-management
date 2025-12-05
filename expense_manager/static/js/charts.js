// Example Chart.js Script (you will connect dynamic data from Django later)

function loadLineChart(ctxId, labels, incomeData, expenseData) {
    const ctx = document.getElementById(ctxId);

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Income',
                    data: incomeData,
                    borderWidth: 2
                },
                {
                    label: 'Expense',
                    data: expenseData,
                    borderWidth: 2
                }
            ]
        },
        options: {
            responsive: true,
        }
    });
}

function loadBarChart(ctxId, labels, amounts) {
    const ctx = document.getElementById(ctxId);

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Amount',
                data: amounts,
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
        }
    });
}
