import random
import gym
from gym import spaces
from src.config import CONFIG
import numpy as np
class VanetRLEnv(gym.Env):
    """A simplified Gym environment for the VANET routing problem."""
    def __init__(self, graph, source, dest):
        super(VanetRLEnv, self).__init__()
        self.graph = graph
        self.source = source
        self.dest = dest
        self.current_node = source
        self.path = [source]
        
        self.max_neighbors = 15
        self.action_space = spaces.Discrete(self.max_neighbors)
        self.observation_space = spaces.Box(low=0, high=CONFIG['area_size'], shape=(4,), dtype=np.float32)

    def reset(self):
        self.current_node = self.source
        self.path = [self.source]
        return self._get_obs()

    def _get_obs(self):
        pos_current = self.graph.nodes[self.current_node]['pos']
        pos_dest = self.graph.nodes[self.dest]['pos']
        return np.array([pos_current[0], pos_current[1], pos_dest[0], pos_dest[1]], dtype=np.float32)

    def step(self, action):
        neighbors = list(self.graph.neighbors(self.current_node))
        
        if action >= len(neighbors) or neighbors[action] in self.path:
            return self._get_obs(), -10, True, {} 

        self.current_node = neighbors[action]
        self.path.append(self.current_node)

        if self.current_node == self.dest:
            reward = 100 - len(self.path)
            done = True
        else:
            reward = -1
            done = False
            
        return self._get_obs(), reward, done, {} 

