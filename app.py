from flask import Flask, jsonify, request
import oracledb

app = Flask(__name__)

# Connection config
DB_USERNAME = "DIFBANK"
DB_PASSWORD = "DIFBANK"
DB_DSN = "(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST=172.16.26.78)(PORT=1521))(CONNECT_DATA=(SID=SIR20448)))"

# Create a DB connection
def get_connection():
    return oracledb.connect(
        user=DB_USERNAME,
        password=DB_PASSWORD,
        dsn=DB_DSN
    )

@app.route("/records", methods=["GET", "POST"])
def get_records():
    """Fetch all rows from a test table"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Replace with your table name
        cursor.execute("SELECT * FROM otp_issues")
        columns = [col[0] for col in cursor.description]
        rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

        cursor.close()
        conn.close()

        return jsonify(rows)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/record", methods=["GET"])
def get_record_by_id():
    """Fetch a row by ID (example: ?id=1)"""
    record_id = request.args.get("id")
    if not record_id:
        return jsonify({"error": "Missing id parameter"}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM otp_issues WHERE id = :id", [record_id])
        row = cursor.fetchone()

        if row:
            columns = [col[0] for col in cursor.description]
            result = dict(zip(columns, row))
        else:
            result = {"error": "Record not found"}

        cursor.close()
        conn.close()

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
