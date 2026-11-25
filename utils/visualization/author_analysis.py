import os

import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

# Natural Earth 110m countries (public domain); geopandas >= 1.0 no longer bundles it.
WORLD_SHAPEFILE = os.path.abspath(os.path.join(
    os.path.dirname(__file__), '..', '..', 'database', 'naturalearth_lowres', 'naturalearth_lowres.shp'))

# Names in author_data.csv that differ from the Natural Earth spelling.
COUNTRY_ALIASES = {
    'United States': 'United States of America',
    'Russian Federation': 'Russia',
    'Viet Nam': 'Vietnam',
    'Czech Republic': 'Czechia',
    'North Macedonia': 'Macedonia',
    'Bosnia and Herzegovina': 'Bosnia and Herz.',
    "Cote d'Ivoire": "Côte d'Ivoire",
    'Brunei Darussalam': 'Brunei',
}


def AuthorAffiliations(author_data, top_n, savePath):
    affiliations_list = author_data['Affiliations'].str.strip()

    # Count affiliation occurrences
    affiliation_counts = affiliations_list.value_counts()

    top_affiliations = affiliation_counts.head(top_n).rename_axis('Affiliation').reset_index(
        name='Number of Authors')

    # Create a bar chart
    plt.figure(figsize=(10, 6))
    plt.barh(top_affiliations['Affiliation'], top_affiliations['Number of Authors'], color='skyblue')
    plt.title('Top {} Author Affiliations'.format(top_n))
    plt.xlabel('Number of Authors')
    plt.ylabel('Affiliation')
    plt.tight_layout()
    plt.savefig(savePath)
    plt.close()


def AuthorProductivity(author_data, author_publication_data, top_n, savePath):
    # Group authors by Author Name and count the number of publications for each author
    author_productivity = author_publication_data.groupby('Author(s) ID').size().reset_index(name='Publication Count')
    # print(author_productivity)
    # Sort authors by productivity
    author_productivity = author_productivity.sort_values(by='Publication Count', ascending=False)
    # print(author_productivity)

    top_authors = author_productivity.head(top_n)

    # An author can have several rows (one per affiliation or name spelling); use one name per author.
    names = author_data.drop_duplicates('Author(s) ID')[['Author(s) ID', 'Author Name']]
    merged_data = top_authors.merge(names, on='Author(s) ID', how='left')

    # Plot by position so two different authors with the same name get separate bars.
    positions = range(len(merged_data))
    plt.figure(figsize=(12, 6))
    plt.bar(positions, merged_data['Publication Count'], color='skyblue')
    plt.xticks(positions, merged_data['Author Name'])
    plt.xlabel('Author Name')
    plt.ylabel('Publication Count')
    plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))  # counts are whole papers
    plt.title('Publication Count by Author')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(savePath)
    plt.close()


def WorldHeatMapAuthor(author_data, savePath):
    # Count the number of authors from each country
    country_counts = author_data['country'].replace(COUNTRY_ALIASES).value_counts().reset_index()
    country_counts.columns = ['country', 'Author Count']

    world = gpd.read_file(WORLD_SHAPEFILE)

    # Merge the world shapefile with the author counts by country name
    world_data = world.merge(country_counts, left_on='name', right_on='country')

    # Create a figure and axis
    fig, ax = plt.subplots(1, 1, figsize=(15, 10))

    # Plot the world map
    world.boundary.plot(ax=ax, linewidth=1)

    # Create a heatmap layer
    if not world_data.empty:  # none of the authors' countries may be on the 110m map
        world_data.plot(column='Author Count', cmap='YlOrRd', linewidth=0.8, ax=ax, edgecolor='0.8', legend=True)

    # # Add labels with author counts for x, y, label in zip(world_data.geometry.centroid.x,
    # world_data.geometry.centroid.y, world_data['Author Count']): ax.text(x, y, f'{label}', fontsize=10,
    # ha='center', va='center')

    ax.set_title('Authors\' Country Heatmap')

    plt.savefig(savePath)
    plt.close(fig)
