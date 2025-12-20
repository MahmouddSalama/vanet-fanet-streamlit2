# ...existing code...
import streamlit as st
import pandas as pd
import numpy as np
import networkx as nx
from src.data_generation import generate_vehicle_data, generate_drone_data
from src.simulation import Simulation
from src.analysis import analyze_and_plot2
from src.visualization import NetworkVisualizer
from src.network import plot_network_topology

def _build_graph_from_positions(positions, dmax):
    graph = nx.Graph()
    node_ids = list(positions.keys())
    for nid in node_ids:
        coords = positions[nid]
        graph.add_node(nid, pos=(coords[0], coords[1]))
    for i in range(len(node_ids)):
        for j in range(i+1, len(node_ids)):
            a = np.array(positions[node_ids[i]][:2])
            b = np.array(positions[node_ids[j]][:2])
            dist = np.linalg.norm(a - b)
            if dist <= dmax:
                graph.add_edge(node_ids[i], node_ids[j], weight=dist)
    return graph

def main():
    st.title("Hybrid VANET-Drone Network Simulation")

    st.sidebar.header("Simulation Configuration")
    num_vehicles = st.sidebar.number_input("Number of Vehicles", min_value=1, value=75)
    num_drones = st.sidebar.number_input("Number of Drones", min_value=1, value=8)
    duration_s = st.sidebar.number_input("Simulation Duration (seconds)", min_value=1, value=300)
    area_size = st.sidebar.number_input("Area Size (meters)", min_value=100, value=1500)
    dmax = st.sidebar.number_input("Max Communication Range (meters)", min_value=1, value=250)
    packets_per_step = st.sidebar.number_input("Packets per Step", min_value=1, value=15)

    visualize_time_s = st.sidebar.slider("Visualize time (s)", min_value=0, max_value=int(duration_s), value=min(150, int(duration_s)), step=1)

    if st.sidebar.button("Run Simulation"):
        vehicle_df = generate_vehicle_data(num_vehicles, duration_s, area_size)
        drone_df = generate_drone_data(num_drones, duration_s, area_size)
        all_movement_data = pd.concat([vehicle_df, drone_df], ignore_index=True)

    
        timestamp_ms = int(visualize_time_s) * 1000
        current_state = all_movement_data[all_movement_data['timestamp_ms'] == timestamp_ms]

        Topology, snapshot_tab, results_tab, analysis_tab = st.tabs(["Network Topology Visualization","Network Snapshot", "Simulation Results", "Analysis"])

        with Topology:
            st.subheader("Network Topology Visualization")
            # Ensure we have positions and types for topology. Prefer the snapshot at visualize_time_s,
            # otherwise fall back to the latest available position per node.
            if not current_state.empty:
                positions = {row['node_id']: (row['x'], row['y'], row.get('z', 0)) for _, row in current_state.iterrows()}
                node_types = {row['node_id']: row['type'] for _, row in current_state.iterrows()}
            else:
                # Fallback: take last known position per node from the whole dataset
                last_entries = all_movement_data.sort_values('timestamp_ms').groupby('node_id').last().reset_index()
                positions = {row['node_id']: (row['x'], row['y'], row.get('z', 0)) for _, row in last_entries.iterrows()}
                node_types = {row['node_id']: row['type'] for _, row in last_entries.iterrows()}
                st.info(f"No exact snapshot at {visualize_time_s}s -> showing latest available topology.")

            # Call the function from src.network and render with Streamlit
            network_fig = plot_network_topology(positions, node_types)
            st.plotly_chart(network_fig, use_container_width=True)
        with snapshot_tab:
            if not current_state.empty:
                positions = {row['node_id']: (row['x'], row['y'], row.get('z', 0)) for _, row in current_state.iterrows()}
                node_types = {row['node_id']: row['type'] for _, row in current_state.iterrows()}
                graph = _build_graph_from_positions(positions, dmax)

                visualizer = NetworkVisualizer()
                fig = visualizer.plot_network_snapshot(graph, positions, node_types, visualize_time_s)
                st.pyplot(fig)
            else:
                st.warning(f"No data available at {visualize_time_s}s (timestamp {timestamp_ms} ms).")

        # Run the main simulation (this is expected to return a DataFrame or similar)
        sim_instance = Simulation(all_movement_data, dmax=dmax)
        results_df = sim_instance.run()

        with results_tab:
            if results_df is not None and not results_df.empty:
                st.subheader("Simulation Results")
                st.write(results_df)
            else:
                st.info("No simulation results to display.")

        with analysis_tab:
            figs = analyze_and_plot2(results_df)
            if figs:
                if len(figs) == 1:
                    st.pyplot(figs[0])
                else:
                    # Create a tab per analysis figure
                    analysis_subtabs = st.tabs([f"Fig {i+1}" for i in range(len(figs))])
                    for t, fig in zip(analysis_subtabs, figs):
                        with t:
                            st.pyplot(fig)
            else:
                st.info("No analysis figures produced for the current results.")
# ...existing code...
if __name__ == "__main__":
    main()
