def detect_bruteforce(df):

    alerts = []

    grouped = df.groupby("user")

    for user, logs in grouped:

        failures = logs[
            logs["event"] == "login_failed"
        ]

        if len(failures) >= 5:

            alerts.append({
                "type": "Brute Force",
                "user": user,
                "count": len(failures)
            })

    return alerts


def detect_powershell(df):

    alerts = []

    keywords = [
        "-enc",
        "encodedcommand",
        "downloadstring",
        "iex",
        "webclient"
    ]

    for _, row in df.iterrows():

        cmd = str(row.get("command","")).lower()

        if any(k in cmd for k in keywords):

            alerts.append({
                "type":"PowerShell Suspeito",
                "user":row["user"],
                "command":cmd
            })

    return alerts

def detect_privileged_logon(df):

    alerts = []

    eventos = df[
        df["Identificação do Evento"] == 4672
    ]

    for _, row in eventos.iterrows():

        alerts.append({
            "severity": "Medium",
            "event_id": 4672,
            "description": "Logon com privilégios especiais",
            "date": row["Data e Hora"]
        })

    return alerts