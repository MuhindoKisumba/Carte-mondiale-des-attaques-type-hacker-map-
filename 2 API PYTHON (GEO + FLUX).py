from flask import Flask, jsonify
import psycopg2
import geoip2.database

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="gestion_ecole",
    user="postgres",
    password="mot_de_passe"
)

reader = geoip2.database.Reader('/usr/share/GeoIP/GeoLite2-City.mmdb')

TARGET_LAT = -1.67   # ex: Goma
TARGET_LON = 29.22

def get_geo(ip):
    try:
        r = reader.city(ip)
        return r.location.latitude, r.location.longitude
    except:
        return 0, 0

@app.route("/map")
def map_data():
    cur = conn.cursor()
    cur.execute("SELECT ip, risk_score FROM v_attack_map LIMIT 100")

    data = []
    for ip, score in cur.fetchall():
        lat, lon = get_geo(ip)

        data.append({
            "from": [lat, lon],
            "to": [TARGET_LAT, TARGET_LON],
            "score": score,
            "ip": ip
        })

    return jsonify(data)

app.run(host="0.0.0.0", port=5000)
