import pandas as pd

def analyze_cricket_data():
    """Analyzes a mock dataset of cricket players to find top performers."""
    
    # Creating mock data (In real projects, you can load a .csv file)
    data = {
        'Player': ['Virat Kohli', 'Rohit Sharma', 'MS Dhoni', 'KL Rahul'],
        'Matches': [250, 240, 350, 150],
        'Runs': [12000, 9500, 10500, 5000],
        'Strike_Rate': [93.2, 89.5, 87.5, 85.0]
    }
    
    # Load data into a Pandas DataFrame
    df = pd.DataFrame(data)
    print("--- Player Statistics ---")
    print(df.to_string(index=False))
    
    print("\n--- Analytics Insights ---")
    # Find the player with the most runs
    top_scorer = df.loc[df['Runs'].idxmax()]
    print(f"Top Run Scorer: {top_scorer['Player']} with {top_scorer['Runs']} runs.")
    
    # Find the player with the highest strike rate
    best_strike_rate = df.loc[df['Strike_Rate'].idxmax()]
    print(f"Highest Strike Rate: {best_strike_rate['Player']} ({best_strike_rate['Strike_Rate']})")

if __name__ == "__main__":
    analyze_cricket_data()
