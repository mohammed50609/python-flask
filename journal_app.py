from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)

# تخزين العمليات مؤقتاً (في الذاكرة فقط)
entries = []

HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>📘 دفتر اليومية</title>
    <style>
        body {
            font-family: "Segoe UI", Arial, sans-serif;
            background: linear-gradient(135deg, #f7f8fc, #e0e7ff);
            color: #222;
            margin: 0;
            padding: 0;
        }
        header {
            background: #4f46e5;
            color: white;
            text-align: center;
            padding: 20px;
            font-size: 22px;
            font-weight: bold;
            letter-spacing: 1px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.15);
        }
        form {
            background: white;
            margin: 30px auto;
            padding: 25px;
            border-radius: 12px;
            width: 350px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        }
        input, select, button, textarea {
            width: 100%;
            margin-top: 10px;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #ccc;
            font-size: 15px;
        }
        button {
            background: #4f46e5;
            color: white;
            font-weight: bold;
            border: none;
            cursor: pointer;
            transition: 0.3s;
        }
        button:hover {
            background: #4338ca;
        }
        table {
            width: 90%;
            margin: 20px auto;
            border-collapse: collapse;
            border-radius: 10px;
            overflow: hidden;
            background: white;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
        th, td {
            padding: 12px 15px;
            text-align: center;
            border-bottom: 1px solid #ddd;
        }
        th {
            background: #4f46e5;
            color: white;
        }
        tfoot td {
            font-weight: bold;
            background: #f3f4f6;
        }
        .empty {
            text-align: center;
            padding: 30px;
            color: #666;
        }
    </style>
</head>
<body>
    <header>📘 دفتر اليومية</header>

    <form method="POST">
        <label>اسم العملية:</label>
        <input type="text" name="name" placeholder="مثلاً: بيع بضاعة" required>

        <label>النوع:</label>
        <select name="type" required>
            <option value="إيراد">إيراد</option>
            <option value="مصروف">مصروف</option>
        </select>

        <label>المبلغ:</label>
        <input type="number" step="0.01" name="amount" placeholder="اكتب المبلغ" required>

        <label>التاريخ:</label>
        <input type="date" name="date" required>

        <label>ملاحظات:</label>
        <textarea name="note" placeholder="اختياري"></textarea>

        <button type="submit">إضافة العملية</button>
    </form>

    {% if entries %}
    <table>
        <thead>
            <tr>
                <th>التاريخ</th>
                <th>اسم العملية</th>
                <th>النوع</th>
                <th>المبلغ</th>
                <th>الملاحظات</th>
            </tr>
        </thead>
        <tbody>
            {% for e in entries %}
            <tr>
                <td>{{ e['date'] }}</td>
                <td>{{ e['name'] }}</td>
                <td>{{ e['type'] }}</td>
                <td>{{ e['amount'] }}</td>
                <td>{{ e['note'] }}</td>
            </tr>
            {% endfor %}
        </tbody>
        <tfoot>
            <tr>
                <td colspan="2">الإجمالي</td>
                <td>📈 الإيرادات: {{ total_income }}</td>
                <td>💸 المصروفات: {{ total_expenses }}</td>
                <td>💰 صافي الربح: {{ net_total }}</td>
            </tr>
        </tfoot>
    </table>
    {% else %}
    <p class="empty">لا توجد عمليات بعد، أضف أول عملية من النموذج أعلاه.</p>
    {% endif %}
</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        type_ = request.form["type"]
        amount = float(request.form["amount"])
        date = request.form["date"]
        note = request.form["note"]
        entries.append({
            "name": name,
            "type": type_,
            "amount": amount,
            "date": date or datetime.now().strftime("%Y-%m-%d"),
            "note": note
        })

    total_income = sum(e["amount"] for e in entries if e["type"] == "إيراد")
    total_expenses = sum(e["amount"] for e in entries if e["type"] == "مصروف")
    net_total = total_income - total_expenses

    return render_template_string(
        HTML, entries=entries,
        total_income=total_income,
        total_expenses=total_expenses,
        net_total=net_total
    )

if __name__ == "__main__":
    app.run(debug=True)
