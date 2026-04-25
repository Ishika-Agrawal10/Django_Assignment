from datetime import datetime


SAMPLE_POSTS = [
    {
        'title': 'Building a Calm Django Blog Interface',
        'slug': 'building-a-calm-django-blog-interface',
        'author': 'Admin',
        'created_at': datetime(2026, 4, 20, 9, 30),
        'content': (
            'A strong blog UI starts with clear spacing, readable type, and a layout that keeps the main story in focus. '
            'This design uses Bootstrap for structure and a custom visual layer for personality.'
        ),
        'image_url': 'https://images.unsplash.com/photo-1499750310107-5fef28a66643?auto=format&fit=crop&w=1200&q=80',
    },
    {
        'title': 'Why Conditional Navigation Improves UX',
        'slug': 'why-conditional-navigation-improves-ux',
        'author': 'Admin',
        'created_at': datetime(2026, 4, 18, 14, 10),
        'content': (
            'Showing the right actions at the right time reduces friction. Guests should see login and signup, '
            'while signed-in users should get direct access to writing, editing, and logging out.'
        ),
        'image_url': 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=1200&q=80',
    },
    {
        'title': 'Dark Mode Is Not Just a Trend',
        'slug': 'dark-mode-is-not-just-a-trend',
        'author': 'Admin',
        'created_at': datetime(2026, 4, 15, 18, 0),
        'content': (
            'A careful dark mode palette is more than inverting colors. It should maintain contrast, hierarchy, '
            'and a premium feel without making the page feel flat or hard to scan.'
        ),
        'image_url': 'https://images.unsplash.com/photo-1517180102449-2b8ed6b2f0fe?auto=format&fit=crop&w=1200&q=80',
    },
]
