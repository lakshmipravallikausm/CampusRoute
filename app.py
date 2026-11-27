
from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db_connection, init_db
from route_algorithm import find_shortest_route

app = Flask(__name__)
app.secret_key = "campusroute_secret_key"

# Initialize database when the application starts
init_db()


@app.route("/")
def index():
    conn = get_db_connection()

    total_locations = conn.execute(
        "SELECT COUNT(*) FROM locations"
    ).fetchone()[0]

    total_departments = conn.execute(
        "SELECT COUNT(*) FROM departments"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        total_locations=total_locations,
        total_departments=total_departments
    )


@app.route("/map")
def campus_map():
    conn = get_db_connection()

    locations = conn.execute(
        "SELECT * FROM locations ORDER BY name"
    ).fetchall()

    conn.close()

    return render_template("map.html", locations=locations)


@app.route("/locations")
def locations():
    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    locations = conn.execute(
        """
        SELECT * FROM locations
        WHERE name LIKE ?
        OR category LIKE ?
        OR building LIKE ?
        ORDER BY name
        """,
        (f"%{search}%", f"%{search}%", f"%{search}%")
    ).fetchall()

    conn.close()

    return render_template(
        "locations.html",
        locations=locations,
        search=search
    )


@app.route("/route", methods=["GET", "POST"])
def route():
    conn = get_db_connection()

    locations = conn.execute(
        "SELECT * FROM locations ORDER BY name"
    ).fetchall()

    conn.close()

    route_path = None
    distance = None
    walking_time = None

    source = ""
    destination = ""

    if request.method == "POST":
        source = request.form.get("source", "").strip()
        destination = request.form.get("destination", "").strip()

        valid_locations = [location["name"] for location in locations]

        if source not in valid_locations or destination not in valid_locations:
            flash("Please select valid campus locations.", "error")

        elif source == destination:
            flash("Source and destination must be different.", "error")

        else:
            route_path = find_shortest_route(source, destination)

            if route_path:
                distance = (len(route_path) - 1) * 100
                walking_time = round(distance / 80)

                conn = get_db_connection()

                conn.execute(
                    """
                    INSERT INTO route_history (source, destination)
                    VALUES (?, ?)
                    """,
                    (source, destination)
                )

                conn.commit()
                conn.close()

                flash("Shortest route found successfully!", "success")

            else:
                flash("No route found between these locations.", "error")

    return render_template(
        "route.html",
        locations=locations,
        source=source,
        destination=destination,
        route_path=route_path,
        distance=distance,
        walking_time=walking_time
    )


@app.route("/departments")
def departments():
    conn = get_db_connection()

    departments = conn.execute(
        "SELECT * FROM departments ORDER BY name"
    ).fetchall()

    conn.close()

    return render_template(
        "departments.html",
        departments=departments
    )


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("contact.html"), 404


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
