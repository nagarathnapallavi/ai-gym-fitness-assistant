import numpy as np

def calculate_joint_angle(a, b, c):
    """
    Requirement #2: Workout Pose Detection Logic.
    Calculates the angle between three biomechanical joint coordinates (e.g., shoulder, elbow, wrist).
    """
    a = np.array(a) # First joint coordinate
    b = np.array(b) # Mid-point joint coordinate (vertex)
    c = np.array(c) # End joint coordinate
    
    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
    angle = np.abs(radians * 180.0 / np.pi)
    
    if angle > 180.0:
        angle = 360 - angle
        
    return angle

def predict_user_behavior(days_active, water_logged_avg, target_goal=2000):
    """
    Requirement #2: Behavior Prediction Model.
    Uses habit metrics to predict compliance likelihood of reaching fitness targets.
    Returns a percentage probability score using a sigmoid logistic function curve.
    """
    if days_active == 0:
        return 0.0
        
    # Consistency factor score computation
    consistency_factor = (water_logged_avg / target_goal) * (days_active / 7.0)
    
    # Mathematical Sigmoid mapping logic to calculate probability curve bounded between 0 and 100%
    probability = 1 / (1 + np.exp(-2 * (consistency_factor - 0.5)))
    return round(float(probability * 100), 1)