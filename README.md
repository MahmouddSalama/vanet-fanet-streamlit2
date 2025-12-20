# VANET-FANET Simulation Project

This project simulates a hybrid Vehicle Ad-hoc Network (VANET) and Drone Ad-hoc Network (FANET) environment. It generates synthetic movement data for vehicles and drones, simulates their interactions, and visualizes the results using Streamlit.

## Project Structure

```
vanet-fanet-streamlit
├── src
│   ├── __init__.py
│   ├── data_generation.py
│   ├── env.py
│   ├── simulation.py
│   ├── visualization.py
│   └── analysis.py
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd vanet-fanet-streamlit
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the Streamlit application, execute the following command in your terminal:
```
streamlit run streamlit_app.py
```

This will start a local server and open the application in your web browser.

## Features

- **Data Generation**: Generate synthetic movement data for vehicles and drones.
- **Simulation**: Run simulations of the VANET and FANET interactions.
- **Visualization**: Visualize the network topology and performance metrics using interactive graphs.
- **Analysis**: Analyze and compare the performance of different routing protocols.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.# vanet-fanet-streamlit2
