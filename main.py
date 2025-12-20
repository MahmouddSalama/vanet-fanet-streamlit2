import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import random
import gym
from gym import spaces
from src.data_generation import generate_vehicle_data, generate_drone_data
from src.simulation import Simulation
from src.analysis import analyze_and_plot

if __name__ == "__main__":
    vehicles=pd.read_csv(r"vanet-fanet-streamlit\data\vehicle_data.csv")
    drones=pd.read_csv(r"vanet-fanet-streamlit\data\drone_data.csv")
  
  
    all_movement_data = pd.concat([vehicles, drones], ignore_index=True)
    
    sim_instance = Simulation(all_movement_data, dmax=250)
    results_df = sim_instance.run()
    
    if not results_df.empty:
        analyze_and_plot(results_df)
    else:
        print("Simulation did not produce any results.")

    print("\n--- Simulation Complete ---")

