def get_trending_items(items, limit=10):
    if items is None:
        raise ValueError('Database connection failed')
    if limit < 0:
        raise ValueError('Limit cannot be negative')
    sorted_items = sorted(items, key=lambda x: x['popularity'], reverse=True)
    return sorted_items[:limit]
