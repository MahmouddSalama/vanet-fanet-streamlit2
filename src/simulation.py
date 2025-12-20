import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import random
import gym
from gym import spaces
from src.config import CONFIG


class Simulation:
    def __init__(self, movement_data, dmax, rl_agent=None):
        """rl_agent: a trained RL agent object (optional). If provided, it
        should support `.predict(obs, deterministic=True)` (stable-baselines
        style) or be a callable that accepts an observation and environment.
        """
        self.movement_data = movement_data
        self.dmax = dmax
        self.timestamps = self.movement_data['timestamp_ms'].unique()
        self.results = []
        self.rl_agent = rl_agent

    def _get_state_at_time(self, timestamp):
        current_state = self.movement_data[self.movement_data['timestamp_ms'] == timestamp]
        positions = {row['node_id']: (row['x'], row['y'], row['z']) for _, row in current_state.iterrows()}
        node_types = {row['node_id']: row['type'] for _, row in current_state.iterrows()}
        return positions, node_types

    def _build_graph(self, positions):
        graph = nx.Graph()
        node_ids = list(positions.keys())
        for node_id, pos in positions.items():
            graph.add_node(node_id, pos=pos[:2])

        for i in range(len(node_ids)):
            for j in range(i + 1, len(node_ids)):
                dist = np.linalg.norm(np.array(positions[node_ids[i]]) - np.array(positions[node_ids[j]]))
                if dist <= self.dmax:
                    graph.add_edge(node_ids[i], node_ids[j], weight=dist)
        return graph

    def _run_routing_protocols(self, graph, num_packets):
        node_ids = list(graph.nodes())
        # Metrics for each protocol. 'olsr-lr' is the RL-enhanced OLSR variant.
        metrics = {'olsr': {'success': 0, 'delays': [], 'hops': []},
                   'olsr-lr': {'success': 0, 'delays': [], 'hops': []}}

        for _ in range(num_packets):
            source, dest = random.sample(node_ids, 2)
            try:
                path = nx.dijkstra_path(graph, source, dest)
                delay = nx.dijkstra_path_length(graph, source, dest, weight='weight')
                metrics['olsr']['success'] += 1
                metrics['olsr']['hops'].append(len(path) - 1)
                metrics['olsr']['delays'].append(delay)
            except nx.NetworkXNoPath:
                pass
            
           
            try:
                from src.env import VanetRLEnv

                if self.rl_agent is not None:
                    env = VanetRLEnv(graph, source, dest)
                    obs = env.reset()
                    done = False
                    total_hops = 0
                    success = False

                    while not done:
                        action = None
                        try:
                            if hasattr(self.rl_agent, 'predict'):
                                action, _ = self.rl_agent.predict(obs, deterministic=True)
                            elif callable(self.rl_agent):
                                try:
                                    action = self.rl_agent(obs, env)
                                except TypeError:
                                    action = self.rl_agent(obs)
                            else:
                                action = env.action_space.sample()
                        except Exception:
                            action = env.action_space.sample()

                        obs, reward, done, info = env.step(int(action))
                        total_hops += 1

                    success = (env.current_node == dest)
                    if success:
                        metrics['olsr-lr']['success'] += 1
                        metrics['olsr-lr']['hops'].append(len(env.path) - 1)
                        delay_val = 0
                        if len(env.path) > 1:
                            for i in range(len(env.path) - 1):
                                try:
                                    delay_val += graph[env.path[i]][env.path[i+1]]['weight']
                                except KeyError:
                                    delay_val += 0
                        metrics['olsr-lr']['delays'].append(delay_val)
                else:
                    current = source
                    visited = {current}
                    path = [current]
                    max_steps = len(graph.nodes())
                    success = False
                    steps = 0

                    while current != dest and steps < max_steps:
                        neighbors = [n for n in graph.neighbors(current) if n not in visited]
                        if not neighbors:
                            break
                        dest_pos = graph.nodes[dest]['pos']
                        next_node = min(neighbors, key=lambda n: np.linalg.norm(np.array(graph.nodes[n]['pos']) - np.array(dest_pos)))
                        visited.add(next_node)
                        path.append(next_node)
                        current = next_node
                        steps += 1

                    if current == dest:
                        metrics['olsr-lr']['success'] += 1
                        metrics['olsr-lr']['hops'].append(len(path) - 1)
                        delay_val = 0
                        if len(path) > 1:
                            for i in range(len(path) - 1):
                                try:
                                    delay_val += graph[path[i]][path[i+1]]['weight']
                                except KeyError:
                                    delay_val += 0
                        metrics['olsr-lr']['delays'].append(delay_val)
            except Exception:
            
                pass
                
        results = {}
    
        for proto in ['olsr', 'olsr-lr']:
            p_metrics = metrics[proto]
            pdr = (p_metrics['success'] / num_packets) * 100
            avg_delay = np.mean(p_metrics['delays']) if p_metrics['delays'] else 0
            avg_hops = np.mean(p_metrics['hops']) if p_metrics['hops'] else 0

            throughput_pps = p_metrics['success']

            avg_payload_bytes = 1024
            throughput_bps = throughput_pps * avg_payload_bytes

        
            control_per_data = 0.5 if proto == 'olsr' else 0.7

            control_pkt_bytes = 128

            overhead_bytes_per_success = control_per_data * control_pkt_bytes
            overhead_ratio = (overhead_bytes_per_success / avg_payload_bytes) if avg_payload_bytes else 0

            results[f'pdr_{proto}'] = pdr
            results[f'avg_delay_{proto}'] = avg_delay
            results[f'avg_hops_{proto}'] = avg_hops
            results[f'throughput_pkts_{proto}'] = throughput_pps
            results[f'throughput_bps_{proto}'] = throughput_bps
            results[f'overhead_bytes_per_success_{proto}'] = overhead_bytes_per_success
            results[f'overhead_ratio_{proto}'] = overhead_ratio
        
        return results

    def run(self):
        for ts in self.timestamps:
            positions, node_types = self._get_state_at_time(ts)
            if len(positions) < 2: continue

            graph = self._build_graph(positions)
            routing_results = self._run_routing_protocols(graph, CONFIG['packets_per_step'])
            
            time_result = {'timestamp_s': ts / 1000, 'num_connections': graph.number_of_edges()}
            time_result.update(routing_results)
            self.results.append(time_result)

        return pd.DataFrame(self.results)