def generate_alerts(metrics):
    alerts = []

    if metrics["total_trips"] > 50:
        alerts.append("🚨 High traffic volume!")

    if metrics["total_fare"] > 2000000:
        alerts.append("💰 High revenue detected!")

    if metrics["peak_hour"] in [17, 18]:
        alerts.append("⏰ Peak hour detected!")

    return alerts