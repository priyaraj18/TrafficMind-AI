
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


# Input Variables
traffic_density = ctrl.Antecedent(
    np.arange(0, 101, 1), 'traffic_density'
)

queue_length = ctrl.Antecedent(
    np.arange(0, 31, 1), 'queue_length'
)

# Output Variable
green_time = ctrl.Consequent(
    np.arange(10, 91, 1), 'green_time'
)


# Membership Functions - Traffic Density
traffic_density['low'] = fuzz.trimf(
    traffic_density.universe, [0, 0, 50]
)

traffic_density['medium'] = fuzz.trimf(
    traffic_density.universe, [20, 50, 80]
)

traffic_density['high'] = fuzz.trimf(
    traffic_density.universe, [50, 100, 100]
)


# Membership Functions - Queue Length
queue_length['short'] = fuzz.trimf(
    queue_length.universe, [0, 0, 15]
)

queue_length['medium'] = fuzz.trimf(
    queue_length.universe, [5, 15, 25]
)

queue_length['long'] = fuzz.trimf(
    queue_length.universe, [15, 30, 30]
)


# Membership Functions - Green Signal Time
green_time['short'] = fuzz.trimf(
    green_time.universe, [10, 10, 40]
)

green_time['medium'] = fuzz.trimf(
    green_time.universe, [25, 50, 75]
)

green_time['long'] = fuzz.trimf(
    green_time.universe, [60, 90, 90]
)


# Fuzzy IF-THEN Rules
rule1 = ctrl.Rule(
    traffic_density['low'] & queue_length['short'],
    green_time['short']
)

rule2 = ctrl.Rule(
    traffic_density['low'] & queue_length['medium'],
    green_time['medium']
)

rule3 = ctrl.Rule(
    traffic_density['low'] & queue_length['long'],
    green_time['medium']
)

rule4 = ctrl.Rule(
    traffic_density['medium'] & queue_length['short'],
    green_time['medium']
)

rule5 = ctrl.Rule(
    traffic_density['medium'] & queue_length['medium'],
    green_time['medium']
)

rule6 = ctrl.Rule(
    traffic_density['medium'] & queue_length['long'],
    green_time['long']
)

rule7 = ctrl.Rule(
    traffic_density['high'] & queue_length['short'],
    green_time['medium']
)

rule8 = ctrl.Rule(
    traffic_density['high'] & queue_length['medium'],
    green_time['long']
)

rule9 = ctrl.Rule(
    traffic_density['high'] & queue_length['long'],
    green_time['long']
)


# Create Fuzzy Control System
traffic_control = ctrl.ControlSystem([
    rule1, rule2, rule3,
    rule4, rule5, rule6,
    rule7, rule8, rule9
])


# Prediction Function
def calculate_green_time(density, queue):

    simulation = ctrl.ControlSystemSimulation(
        traffic_control
    )

    simulation.input['traffic_density'] = density
    simulation.input['queue_length'] = queue

    simulation.compute()

    return round(simulation.output['green_time'], 2)
