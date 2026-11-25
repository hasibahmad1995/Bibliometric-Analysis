def drop_exact_duplicates(literature_data, author_data, author_publication_data):
    """Remove rows that are exact copies of another row in each of the three tables.

    The Scopus-derived files repeat some rows verbatim (for example 5,931 of the
    25,193 paper rows), which would count those papers, authors and links twice.
    Rows that share an ID but differ in some value, such as an author listed with
    two affiliations, are kept.
    """
    return (
        literature_data.drop_duplicates(ignore_index=True),
        author_data.drop_duplicates(ignore_index=True),
        author_publication_data.drop_duplicates(ignore_index=True),
    )
