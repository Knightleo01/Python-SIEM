from flask import Flask, render_template, request
import xml.etree.ElementTree as ET
import os
from collections import Counter
import plotly.express as px

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

EVENT_MAP = {
    4624: ("INFO", "Logon bem-sucedido"),
    4625: ("MEDIUM", "Falha de logon"),
    4672: ("MEDIUM", "Privilégios especiais atribuídos"),
    4688: ("HIGH", "Novo processo criado"),
    4720: ("HIGH", "Novo usuário criado"),
    4728: ("CRITICAL", "Usuário adicionado a grupo privilegiado"),
    4732: ("CRITICAL", "Usuário adicionado ao grupo Administradores")
}

RISK_POINTS = {
    4625: 2,
    4672: 3,
    4688: 5,
    4720: 15,
    4728: 25,
    4732: 25
}


def calculate_risk_score(counter):

    score = 0

    for event_id, count in counter.items():

        if event_id in RISK_POINTS:
            score += RISK_POINTS[event_id] * count

    return min(score, 100)


def parse_windows_xml(xml_path):

    tree = ET.parse(xml_path)
    root = tree.getroot()

    total_events = 0
    event_counter = Counter()

    for elem in root.iter():

        if "EventID" not in elem.tag:
            continue

        try:

            event_id = int(elem.text)

            total_events += 1
            event_counter[event_id] += 1

        except:
            pass

    alerts = []

    for event_id, count in event_counter.items():

        if event_id in EVENT_MAP:

            severity, description = EVENT_MAP[event_id]

            alerts.append({
                "event_id": event_id,
                "severity": severity,
                "description": description,
                "count": count
            })

    alerts.sort(
        key=lambda x: x["count"],
        reverse=True
    )

    return alerts, total_events, event_counter


@app.route("/", methods=["GET", "POST"])
def dashboard():

    alerts = []
    summary = None
    graph_html = None

    if request.method == "POST":

        file = request.files.get("arquivo")

        if file:

            file_path = os.path.join(
                UPLOAD_FOLDER,
                file.filename
            )

            file.save(file_path)

            alerts, total_events, event_counter = parse_windows_xml(
                file_path
            )

            risk_score = calculate_risk_score(
                event_counter
            )

            top_events = dict(
                sorted(
                    event_counter.items(),
                    key=lambda x: x[1],
                    reverse=True
                )[:10]
            )

            fig = px.bar(
                x=[str(x) for x in top_events.keys()],
                y=list(top_events.values()),
                title="Top 10 Event IDs"
            )

            graph_html = fig.to_html(
                full_html=False
            )

            summary = {
                "total_events": total_events,
                "total_alerts": len(alerts),
                "risk_score": risk_score
            }

    return render_template(
        "dashboard.html",
        alerts=alerts,
        summary=summary,
        graph_html=graph_html
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )