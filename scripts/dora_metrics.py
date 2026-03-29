def calcular_dora(deployments, cambios_totales, cambios_fallidos, lead_times_horas, incidentes):
    deployment_frequency = len(deployments)

    lead_time_promedio = (
        sum(lead_times_horas) / len(lead_times_horas)
        if lead_times_horas else 0
    )

    change_failure_rate = (
        (cambios_fallidos / cambios_totales) * 100
        if cambios_totales > 0 else 0
    )

    mttr = (
        sum(incidentes) / len(incidentes)
        if incidentes else 0
    )

    return {
        "deployment_frequency": deployment_frequency,
        "lead_time_promedio_horas": lead_time_promedio,
        "change_failure_rate_pct": change_failure_rate,
        "mttr_horas": mttr
    }


if __name__ == "__main__":
    resultado = calcular_dora(
        deployments=["2026-03-20", "2026-03-22", "2026-03-25"],
        cambios_totales=10,
        cambios_fallidos=1,
        lead_times_horas=[5, 8, 6, 7],
        incidentes=[2, 3]
    )

    for k, v in resultado.items():
        print(f"{k}: {v}")