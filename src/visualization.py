# class NetworkVisualizer:
#     """Handles plotting the network graph."""
    
#     def plot_network_snapshot(self, graph, positions, node_types, timestamp_s):
#         import matplotlib.pyplot as plt
#         import networkx as nx
        
#         plt.figure(figsize=(12, 12))
        
#         vehicle_nodes = [n for n, t in node_types.items() if t == 'vehicle']
#         drone_nodes = [n for n, t in node_types.items() if t == 'drone']

#         pos_2d = {node: (coords[0], coords[1]) for node, coords in positions.items()}

#         nx.draw_networkx_nodes(graph, pos_2d, nodelist=vehicle_nodes, node_color='skyblue', node_size=150, label='Vehicles')
#         nx.draw_networkx_nodes(graph, pos_2d, nodelist=drone_nodes, node_color='salmon', node_size=300, node_shape='s', label='Drones')
#         nx.draw_networkx_edges(graph, pos_2d, alpha=0.7, edge_color='gray')
#         nx.draw_networkx_labels(graph, pos_2d, font_size=8)
        
#         plt.title(f'Network Topology at {timestamp_s} seconds', fontsize=16)
#         plt.xlabel('X Coordinate (m)')
#         plt.ylabel('Y Coordinate (m)')
#         plt.xlim(0, 1500)
#         plt.ylim(0, 1500)
#         plt.legend()
#         plt.grid(True)
#         plt.show()

import matplotlib.pyplot as plt
import networkx as nx
from src.config import CONFIG

class NetworkVisualizer:

    def plot_network_snapshot(self, graph: nx.Graph, positions: dict, node_types: dict, timestamp_s: int):
      
        fig = plt.figure(figsize=(10, 10))
        ax = fig.add_subplot(1, 1, 1)

        # Prepare 2D positions
        pos_2d = {node: (coords[0], coords[1]) for node, coords in positions.items()}

        vehicle_nodes = [n for n, t in node_types.items() if t == 'vehicle']
        drone_nodes = [n for n, t in node_types.items() if t == 'drone']

        nx.draw_networkx_edges(graph, pos_2d, ax=ax, alpha=0.6, edge_color='gray')
        nx.draw_networkx_nodes(graph, pos_2d, nodelist=vehicle_nodes, node_color='skyblue', node_size=120, ax=ax, label='Vehicles')
        nx.draw_networkx_nodes(graph, pos_2d, nodelist=drone_nodes, node_color='salmon', node_size=260, node_shape='s', ax=ax, label='Drones')
        nx.draw_networkx_labels(graph, pos_2d, font_size=7, ax=ax)

        ax.set_title(f'Network Topology at {timestamp_s} s')
        ax.set_xlabel('X (m)')
        ax.set_ylabel('Y (m)')
        ax.legend()
        ax.grid(True)

        plt.tight_layout()
        return fig
    
    
    def plot_network_snapshot2(self, graph, positions, node_types, timestamp_s):
        plt.figure(figsize=(12, 12))
        
        vehicle_nodes = [n for n, t in node_types.items() if t == 'vehicle']
        drone_nodes = [n for n, t in node_types.items() if t == 'drone']

        pos_2d = {node: (coords[0], coords[1]) for node, coords in positions.items()}

        nx.draw_networkx_nodes(graph, pos_2d, nodelist=vehicle_nodes, node_color='skyblue', node_size=150, label='Vehicles')
        nx.draw_networkx_nodes(graph, pos_2d, nodelist=drone_nodes, node_color='salmon', node_size=300, node_shape='s', label='Drones')
        nx.draw_networkx_edges(graph, pos_2d, alpha=0.7, edge_color='gray')
        nx.draw_networkx_labels(graph, pos_2d, font_size=8)
        
        plt.title(f'Network Topology at {timestamp_s} seconds', fontsize=16)
        plt.xlabel('X Coordinate (m)')
        plt.ylabel('Y Coordinate (m)')
        plt.xlim(0, CONFIG['area_size'])
        plt.ylim(0, CONFIG['area_size'])
        plt.legend()
        plt.grid(True)
        plt.show()
