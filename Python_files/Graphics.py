import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

# --- Create a directory for images ---
if not os.path.exists('images'):
    os.makedirs('images')
    print("Folder 'images' created.")

# --- Load and preprocess data ---
try:
    main_data = pd.read_csv('dataset/IMDB_processed_data.csv')
except FileNotFoundError:
    print("Error: File 'dataset/IMDB_processed_data.csv' not found. Please ensure the file path is correct.")
    exit() # Exit the script if the file is not found

def runtime_to_minutes(runtime_str):
    """Converts a runtime string (e.g., '2h 22m') into total minutes."""
    try:
        h, m = 0, 0
        if 'h' in runtime_str:
            h = int(runtime_str.split('h')[0])
            if 'm' in runtime_str:
                m = int(runtime_str.split('h')[1].replace('m', '').strip())
        elif 'm' in runtime_str:
            m = int(runtime_str.replace('m', '').strip())
        return h * 60 + m
    except (ValueError, AttributeError):
        # Return None to handle or filter out conversion errors
        return None

main_data['Runtime_min'] = main_data['Runtime'].apply(runtime_to_minutes)
# Drop rows where runtime conversion failed to avoid errors in calculations
main_data.dropna(subset=['Runtime_min'], inplace=True)
main_data['Runtime_min'] = main_data['Runtime_min'].astype(int)

print("Runtime conversion example:")
print(main_data[['Title','Runtime','Runtime_min']].head())
print("-" * 30)


# --- 1. Plot: Distribution of films by year ---
plt.figure(figsize=(12, 6))
sns.histplot(main_data['Release'], bins=30, kde=False, color='skyblue')
plt.title('Distribution of the Top 250 Films by Year of Release')
plt.xlabel('Year of Release')
plt.ylabel('Number of Films')

# Save the plot
plt.savefig('images/distribution_by_year.png')
print("Plot 'distribution_by_year.png' saved to 'images' folder.")
plt.show()
plt.close()


# --- 2. Plot: Average rating by year ---
avg_ratings_by_year = main_data.groupby('Release')['Ratings'].mean()
plt.figure(figsize=(12, 6))
sns.lineplot(x=avg_ratings_by_year.index, y=avg_ratings_by_year.values, marker='o')
plt.title('Average Rating of Top 250 Films by Year')
plt.xlabel('Year of Release')
plt.ylabel('Average Rating')

# Save the plot
plt.savefig('images/average_rating_by_year.png')
print("Plot 'average_rating_by_year.png' saved to 'images' folder.")
plt.show()
plt.close()


# --- 3. Plot: Heatmap of the "ideal" film ---
df = main_data.copy()

df['Decade'] = (df['Release'] // 10) * 10

# Improved binning to include all films
bins = [0, 90, 120, 150, 180, df['Runtime_min'].max() + 1]
labels = ['<90m', '90-120m', '120-150m', '150-180m', '180m+']
df['Runtime_group'] = pd.cut(df['Runtime_min'], bins=bins, labels=labels, right=False)

# Create the pivot table for the heatmap
pivot_table = df.pivot_table(index='Decade', columns='Runtime_group', values='Ratings', aggfunc='mean')

plt.figure(figsize=(12, 8)) # Slightly increased size for better readability
sns.heatmap(pivot_table, annot=True, fmt='.2f', cmap='YlGnBu', cbar_kws={'label': 'Average IMDb Rating'})
plt.title("Portrait of the 'Ideal' Film (Decade × Duration)")
plt.xlabel("Film Duration")
plt.ylabel("Decade of Release")

# Save the plot
# bbox_inches='tight' ensures all labels are saved correctly
plt.savefig('images/ideal_film_heatmap.png', bbox_inches='tight')
print("Plot 'ideal_film_heatmap.png' saved to 'images' folder.")
plt.show()
plt.close()

print("-" * 30)
print("All plots have been successfully generated and saved.")
