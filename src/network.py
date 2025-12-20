
import streamlit as st
import sys
import os
import plotly.graph_objects as go
import plotly.express as px

def plot_network_topology(positions, node_types):
    """Create interactive network topology plot using plotly"""
    fig = go.Figure()
    
    # Plot vehicles
    vehicle_positions = {k: v for k, v in positions.items() if node_types[k] == 'vehicle'}
    if vehicle_positions:
        x = [pos[0] for pos in vehicle_positions.values()]
        y = [pos[1] for pos in vehicle_positions.values()]
        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode='markers',
            name='Vehicles',
            marker=dict(size=10, color='blue'),
            hovertext=list(vehicle_positions.keys())
        ))
    
    # Plot drones
    drone_positions = {k: v for k, v in positions.items() if node_types[k] == 'drone'}
    if drone_positions:
        x = [pos[0] for pos in drone_positions.values()]
        y = [pos[1] for pos in drone_positions.values()]
        z = [pos[2] for pos in drone_positions.values()]
        fig.add_trace(go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            name='Drones',
            marker=dict(size=8, color='red'),
            hovertext=list(drone_positions.keys())
        ))
    
    fig.update_layout(
        title="Network Topology",
        scene=dict(
            xaxis_title="X (meters)",
            yaxis_title="Y (meters)",
            zaxis_title="Z (meters)"
        ),
        height=800
    )
    
    return fig