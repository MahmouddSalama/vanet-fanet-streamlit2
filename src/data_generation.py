import numpy as np
import pandas as pd
import random

def generate_vehicle_data(num_vehicles, duration_s, area_size, grid_spacing=200):
    timestamps = np.arange(0, duration_s * 1000, 1000)
    data = []
    
    vehicles = {}
    for i in range(num_vehicles):
        start_on_x = random.choice([True, False])
        if start_on_x:
            x = random.choice(np.arange(0, area_size, grid_spacing))
            y = np.random.rand() * area_size
            direction = random.choice([90, 270])  # North or South
        else:
            x = np.random.rand() * area_size
            y = random.choice(np.arange(0, area_size, grid_spacing))
            direction = random.choice([0, 180])  # East or West
            
        vehicles[f'v_{i}'] = {
            'x': x, 'y': y,
            'speed': np.random.uniform(8, 22), 'dir': direction
        }

    for ts in timestamps:
        for vid, state in vehicles.items():
            data.append({'timestamp_ms': ts, 'node_id': vid, 'x': state['x'], 'y': state['y'], 'z': 0, 'type': 'vehicle'})
            
            rad = np.deg2rad(state['dir'])
            state['x'] += state['speed'] * np.cos(rad)
            state['y'] += state['speed'] * np.sin(rad)

            is_on_vertical_grid = any(abs(state['x'] - g) < state['speed'] for g in np.arange(0, area_size, grid_spacing))
            is_on_horizontal_grid = any(abs(state['y'] - g) < state['speed'] for g in np.arange(0, area_size, grid_spacing))

            if is_on_vertical_grid and is_on_horizontal_grid:  # At an intersection
                turn_choice = np.random.choice(['straight', 'left', 'right'], p=[0.7, 0.15, 0.15])
                if turn_choice == 'left':
                    state['dir'] = (state['dir'] + 90) % 360
                elif turn_choice == 'right':
                    state['dir'] = (state['dir'] - 90 + 360) % 360
            
            state['x'] %= area_size
            state['y'] %= area_size
            
    return pd.DataFrame(data)

def generate_drone_data(num_drones, duration_s, area_size):
    timestamps = np.arange(0, duration_s * 1000, 1000)
    data = []
    drones = {f'd_{i}': {
        'cx': np.random.uniform(200, area_size - 200), 'cy': np.random.uniform(200, area_size - 200),
        'radius': np.random.uniform(100, 200), 'speed': np.random.uniform(15, 30),
        'z': np.random.uniform(75, 150)
    } for i in range(num_drones)}

    for ts in timestamps:
        for did, state in drones.items():
            angle = (state['speed'] / state['radius']) * (ts / 1000)
            x = state['cx'] + state['radius'] * np.cos(angle)
            y = state['cy'] + state['radius'] * np.sin(angle)
            data.append({'timestamp_ms': ts, 'node_id': did, 'x': x, 'y': y, 'z': state['z'], 'type': 'drone'})
            
    return pd.DataFrame(data)