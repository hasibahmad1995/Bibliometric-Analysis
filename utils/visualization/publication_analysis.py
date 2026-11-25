from matplotlib import pyplot as plt
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap

def shorten(text, max_length=60):
    """Cut text to max_length characters, ending with '...' when it was cut."""
    text = str(text)
    return text if len(text) <= max_length else text[:max_length - 3].rstrip() + '...'


def influence_factor_rank(top_n, literature_data, savePath):
    top_ten_influence = literature_data.sort_values(by='Influence Factor', ascending=False).head(top_n)

    colors = [(0.40, 0.85, 0.50), (1.0, 0.38, 0.45)]
    gradient = LinearSegmentedColormap.from_list('CustomGradient', colors, N=len(top_ten_influence))

    # Plot by position so two papers with the same title get separate bars.
    positions = range(len(top_ten_influence))
    plt.figure(figsize=(12, 6))
    plt.barh(positions, top_ten_influence['Influence Factor'],
             color=[gradient(i / len(top_ten_influence)) for i in range(len(top_ten_influence))])
    plt.yticks(positions, [shorten(title) for title in top_ten_influence['Title']])
    plt.xlabel('Influence Factor')
    plt.ylabel('Paper Title')
    plt.title('Top {} Papers by Influence Factor'.format(top_n))
    plt.gca().invert_yaxis()
    plt.tight_layout()  # keep the long title labels inside the image
    plt.savefig(savePath)
    plt.close()


def YearlyPublicationTrends(literature_data, savePath):
    # Group data by year and count the publications
    yearly_publications = literature_data.groupby('Year').size().reset_index(name='Publication Count')

    # Create a line plot
    plt.figure(figsize=(14, 10))
    plt.plot(yearly_publications['Year'], yearly_publications['Publication Count'], marker='o', linestyle='-')
    plt.title('Yearly Publication Trends')
    plt.xlabel('Year')
    plt.ylabel('Number of Publications')
    plt.grid(True)
    # Set x-axis ticks to show every year
    plt.xticks(yearly_publications['Year'], rotation=45)  # Adjust rotation for better readability
    plt.savefig(savePath)
    plt.close()


def SourceTitleAnalysis(literature_data, top_n, savePath):
    # Select the top N source titles with the highest publication counts
    top_source_titles = literature_data['Source title'].value_counts().head(top_n)
    # Create a bar chart
    plt.figure(figsize=(12, 6))
    sns.barplot(x=top_source_titles.values, y=top_source_titles.index, hue=top_source_titles.index,
                palette='viridis', legend=False)
    plt.title('Top Source Titles by Publication Count')
    plt.xlabel('Publication Count')
    plt.ylabel('Source Title')
    plt.grid(axis='x')
    plt.tight_layout()
    plt.savefig(savePath)
    plt.close()
