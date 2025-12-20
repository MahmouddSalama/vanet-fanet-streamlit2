import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from typing import List


def _first_col(df: pd.DataFrame, candidates):
    for c in candidates:
        if c in df.columns:
            return c
    return None


def analyze_and_plot(df):
   
    print("\n[Phase 4] Analyzing and visualizing final results...")
    if df is None or df.empty:
        print("No results to analyze")
        return
    print("Performance Metrics Summary:\n", df.describe())

    # determine time column
    time_col = _first_col(df, ['timestamp_s', 'timestamp_ms'])
    if time_col == 'timestamp_ms':
        times = df['timestamp_ms'] / 1000.0
    else:
        times = df['timestamp_s'] if 'timestamp_s' in df.columns else df.index.astype(float)

    # select PDR and delay columns (compatibility)
    pdr_olsr_col = _first_col(df, ['pdr_olsr'])
    pdr_rl_col = _first_col(df, ['pdr_olsr-lr', 'pdr_rl'])

    avg_delay_olsr_col = _first_col(df, ['avg_delay_olsr'])
    avg_delay_rl_col = _first_col(df, ['avg_delay_olsr-lr', 'avg_delay_rl'])

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 15), sharex=True)
    fig.suptitle('Simulation Performance Analysis', fontsize=18)

    # Plot 1: PDR
    if pdr_olsr_col is not None:
        ax1.plot(times, df[pdr_olsr_col], 'b-o', markersize=4, label='Traditional OLSR (Dijkstra)')
    if pdr_rl_col is not None:
        ax1.plot(times, df[pdr_rl_col], 'g--x', markersize=4, label='Enhanced OLSR (RL)')
    ax1.set_ylabel('Packet Delivery Ratio (%)', fontsize=12)
    ax1.set_title('Protocol PDR Comparison', fontsize=14)
    ax1.legend()
    ax1.grid(True, linestyle=':')
    ax1.set_ylim(0, 105)

    # Plot 2: Average Delay
    if avg_delay_olsr_col is not None:
        ax2.plot(times, df[avg_delay_olsr_col], 'm-o', markersize=4, label='Traditional OLSR Delay')
    if avg_delay_rl_col is not None:
        ax2.plot(times, df[avg_delay_rl_col], 'c--x', markersize=4, label='Enhanced OLSR Delay')
    ax2.set_ylabel('Average Delay', fontsize=12)
    ax2.set_title('Average End-to-End Delay', fontsize=14)
    ax2.legend()
    ax2.grid(True, linestyle=':')

    # Plot 3: Network Connectivity
    if 'num_connections' in df.columns:
        ax3.plot(times, df['num_connections'], 'r-', label='Active Network Connections')
    ax3.set_xlabel('Time (s)', fontsize=12)
    ax3.set_ylabel('Number of Connections', fontsize=12)
    ax3.set_title('Network Connectivity', fontsize=14)
    ax3.legend()
    ax3.grid(True, linestyle=':')

    # Optionally show throughput/overhead if present
    throughput_olsr = _first_col(df, ['throughput_pkts_olsr'])
    throughput_rl = _first_col(df, ['throughput_pkts_olsr-lr', 'throughput_pkts_rl'])
    if throughput_olsr or throughput_rl:
        fig2, ax = plt.subplots(figsize=(12, 4))
        if throughput_olsr:
            ax.plot(times, df[throughput_olsr], label='Throughput pkts OLSR')
        if throughput_rl:
            ax.plot(times, df[throughput_rl], label='Throughput pkts OLSR-LR')
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Throughput (pkts / step)')
        ax.set_title('Per-step Throughput')
        ax.legend()
        ax.grid(True, linestyle=':')

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from typing import List


def analyze_and_plot2(results_df: pd.DataFrame) -> List[plt.Figure]:
    figs: List[plt.Figure] = []
    if results_df is None or results_df.empty:
        return figs

    df = results_df.copy()
    if 'timestamp_ms' in df.columns:
        df['time_s'] = df['timestamp_ms'] / 1000.0
    elif 'timestamp_s' in df.columns:
        df['time_s'] = df['timestamp_s']
    else:
        df['time_s'] = df.index.astype(float)

    pdr_olsr = _first_col(df, ['pdr_olsr'])
    pdr_rl = _first_col(df, ['pdr_olsr-lr', 'pdr_rl'])

    avg_delay_olsr = _first_col(df, ['avg_delay_olsr'])
    avg_delay_rl = _first_col(df, ['avg_delay_olsr-lr', 'avg_delay_rl'])

    if pdr_olsr or pdr_rl or avg_delay_olsr or avg_delay_rl or 'num_connections' in df.columns:
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 14), sharex=True)
        fig.suptitle('Simulation Performance Analysis', fontsize=16)

        if pdr_olsr or pdr_rl:
            if pdr_olsr:
                ax1.plot(df['time_s'], df[pdr_olsr], 'b-o', markersize=4, label='Traditional OLSR (Dijkstra)')
            if pdr_rl:
                ax1.plot(df['time_s'], df[pdr_rl], 'g--x', markersize=4, label='Enhanced OLSR (RL)')
            ax1.set_ylabel('Packet Delivery Ratio (%)')
            ax1.set_ylim(0, 105)
            ax1.set_title('Protocol PDR Comparison')
            ax1.legend()
            ax1.grid(True, linestyle=':')

        if avg_delay_olsr or avg_delay_rl:
            if avg_delay_olsr:
                ax2.plot(df['time_s'], df[avg_delay_olsr], 'm-o', markersize=4, label='Traditional OLSR Delay')
            if avg_delay_rl:
                ax2.plot(df['time_s'], df[avg_delay_rl], 'c--x', markersize=4, label='Enhanced OLSR Delay')
            ax2.set_ylabel('Average Delay (s or ms)')
            ax2.set_title('Average End-to-End Delay')
            ax2.legend()
            ax2.grid(True, linestyle=':')

        if 'num_connections' in df.columns:
            ax3.plot(df['time_s'], df['num_connections'], 'r-', label='Active Network Connections')
            ax3.set_xlabel('Time (s)')
            ax3.set_ylabel('Number of Connections')
            ax3.set_title('Network Connectivity')
            ax3.legend()
            ax3.grid(True, linestyle=':')

        plt.tight_layout(rect=[0, 0.03, 1, 0.95])
        figs.append(fig)

    if 'delivered' in df.columns:
        try:
            series = df.groupby('time_s')['delivered'].sum()
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(series.index, series.values, marker='o')
            ax.set_xlabel('Time (s)')
            ax.set_ylabel('Delivered packets')
            ax.set_title('Delivered Packets over Time')
            ax.grid(True)
            figs.append(fig)
        except Exception:
            pass

    if {'sent', 'delivered'}.issubset(df.columns):
        try:
            agg = df.groupby('time_s')[['sent', 'delivered']].sum()
            ratio = (agg['delivered'] / agg['sent']).replace([np.inf, -np.inf], np.nan).fillna(0)
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(agg.index, ratio.values, marker='s', color='green')
            ax.set_xlabel('Time (s)')
            ax.set_ylabel('Success ratio')
            ax.set_title('Packet Success Ratio over Time')
            ax.set_ylim(0, 1.05)
            ax.grid(True)
            figs.append(fig)
        except Exception:
            pass

    if 'degree' in df.columns:
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.hist(df['degree'].dropna(), bins=20, color='orange')
        ax.set_xlabel('Degree')
        ax.set_ylabel('Count')
        ax.set_title('Node Degree Distribution (aggregated)')
        figs.append(fig)

    return figs
