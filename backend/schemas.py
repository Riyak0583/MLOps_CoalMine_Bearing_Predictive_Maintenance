# To define the 24 sensor features your API will receive.



from pydantic import BaseModel


class BearingPredictionInput(BaseModel):

    vibration_rms: float
    vibration_peak: float
    vibration_kurtosis: float
    vibration_crest_factor: float

    bpfo_amplitude: float
    bpfi_amplitude: float
    bsf_amplitude: float
    ftf_amplitude: float

    bearing_temperature: float
    acoustic_level: float
    rotational_speed: float
    ambient_temperature: float

    humidity: float
    dust_concentration: float
    moisture_level: float
    operating_hours: float

    conveyor_load: float
    belt_speed: float
    motor_current: float
    lubrication_age_hours: float

    last_maintenance_hours: float
    previous_failure_count: float
    seal_condition_score: float
    bearing_age_months: float
