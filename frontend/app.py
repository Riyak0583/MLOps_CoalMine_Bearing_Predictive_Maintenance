
import gradio as gr
import requests


API_URL = "http://127.0.0.1:8000/predict"


def predict_failure(
    vibration_rms, vibration_peak, vibration_kurtosis,
    vibration_crest_factor, bpfo_amplitude, bpfi_amplitude,
    bsf_amplitude, ftf_amplitude, bearing_temperature,
    acoustic_level, rotational_speed, ambient_temperature,
    humidity, dust_concentration, moisture_level, operating_hours,
    conveyor_load, belt_speed, motor_current, lubrication_age_hours,
    last_maintenance_hours, previous_failure_count,
    seal_condition_score, bearing_age_months
):

    input_data = {
        "vibration_rms": vibration_rms,
        "vibration_peak": vibration_peak,
        "vibration_kurtosis": vibration_kurtosis,
        "vibration_crest_factor": vibration_crest_factor,
        "bpfo_amplitude": bpfo_amplitude,
        "bpfi_amplitude": bpfi_amplitude,
        "bsf_amplitude": bsf_amplitude,
        "ftf_amplitude": ftf_amplitude,
        "bearing_temperature": bearing_temperature,
        "acoustic_level": acoustic_level,
        "rotational_speed": rotational_speed,
        "ambient_temperature": ambient_temperature,
        "humidity": humidity,
        "dust_concentration": dust_concentration,
        "moisture_level": moisture_level,
        "operating_hours": operating_hours,
        "conveyor_load": conveyor_load,
        "belt_speed": belt_speed,
        "motor_current": motor_current,
        "lubrication_age_hours": lubrication_age_hours,
        "last_maintenance_hours": last_maintenance_hours,
        "previous_failure_count": previous_failure_count,
        "seal_condition_score": seal_condition_score,
        "bearing_age_months": bearing_age_months
    }

    try:
        response = requests.post(API_URL, json=input_data, timeout=30)
        response.raise_for_status()

        result = response.json()

        if result["prediction"] == 1:
            return "⚠️ BEARING FAILURE EXPECTED WITHIN 7 DAYS"

        return "✅ NO BEARING FAILURE EXPECTED WITHIN 7 DAYS"

    except requests.exceptions.RequestException as e:
        return f"API Error: {str(e)}"


with gr.Blocks(
    title="CoalMine Predictive Maintenance Dashboard",
    theme=gr.themes.Soft(),
    css="""
    .gradio-container {
        max-width: 1200px !important;
        margin: auto !important;
    }
    """
) as demo:

    gr.Markdown("""
    # ⛏️ CoalMine Predictive Maintenance System

    ### AI-Powered Bearing Failure Prediction

    Enter the bearing sensor readings below to predict potential
    bearing failure within the next 7 days.
    """)

    gr.Markdown("---")

    with gr.Accordion("1. Vibration & Frequency Parameters", open=True):

        with gr.Row():
            vibration_rms = gr.Number(label="Vibration RMS", value=0)
            vibration_peak = gr.Number(label="Vibration Peak", value=0)
            vibration_kurtosis = gr.Number(label="Vibration Kurtosis", value=0)
            vibration_crest_factor = gr.Number(label="Vibration Crest Factor", value=0)

        with gr.Row():
            bpfo_amplitude = gr.Number(label="BPFO Amplitude", value=0)
            bpfi_amplitude = gr.Number(label="BPFI Amplitude", value=0)
            bsf_amplitude = gr.Number(label="BSF Amplitude", value=0)
            ftf_amplitude = gr.Number(label="FTF Amplitude", value=0)

    with gr.Accordion("2. Temperature & Environmental Parameters", open=True):

        with gr.Row():
            bearing_temperature = gr.Number(label="Bearing Temperature", value=0)
            ambient_temperature = gr.Number(label="Ambient Temperature", value=0)
            acoustic_level = gr.Number(label="Acoustic Level", value=0)
            humidity = gr.Number(label="Humidity", value=0)

        with gr.Row():
            dust_concentration = gr.Number(label="Dust Concentration", value=0)
            moisture_level = gr.Number(label="Moisture Level", value=0)

    with gr.Accordion("3. Operating Conditions", open=True):

        with gr.Row():
            rotational_speed = gr.Number(label="Rotational Speed", value=0)
            operating_hours = gr.Number(label="Operating Hours", value=0)
            conveyor_load = gr.Number(label="Conveyor Load", value=0)

        with gr.Row():
            belt_speed = gr.Number(label="Belt Speed", value=0)
            motor_current = gr.Number(label="Motor Current", value=0)

    with gr.Accordion("4. Maintenance & Bearing Health", open=True):

        with gr.Row():
            lubrication_age_hours = gr.Number(label="Lubrication Age (Hours)", value=0)
            last_maintenance_hours = gr.Number(label="Last Maintenance (Hours)", value=0)
            previous_failure_count = gr.Number(label="Previous Failure Count", value=0)

        with gr.Row():
            seal_condition_score = gr.Number(label="Seal Condition Score", value=0)
            bearing_age_months = gr.Number(label="Bearing Age (Months)", value=0)

    gr.Markdown("---")

    predict_button = gr.Button(
        "🔍 Predict Bearing Failure",
        variant="primary",
        size="lg"
    )

    prediction_output = gr.Textbox(
        label="Prediction Result",
        interactive=False,
        lines=2
    )

    predict_button.click(
        fn=predict_failure,
        inputs=[
            vibration_rms, vibration_peak, vibration_kurtosis,
            vibration_crest_factor, bpfo_amplitude, bpfi_amplitude,
            bsf_amplitude, ftf_amplitude, bearing_temperature,
            acoustic_level, rotational_speed, ambient_temperature,
            humidity, dust_concentration, moisture_level, operating_hours,
            conveyor_load, belt_speed, motor_current, lubrication_age_hours,
            last_maintenance_hours, previous_failure_count,
            seal_condition_score, bearing_age_months
        ],
        outputs=prediction_output
    )

    gr.Markdown("""
    ---
    **Project:** CoalMine Bearing Predictive Maintenance

    **Technology:** FLAML | FastAPI | Gradio | Python
    """)


if __name__ == "__main__":
    demo.launch()
