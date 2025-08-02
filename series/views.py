from django.shortcuts import render

def home(request):
    """
    This view renders the home page with a list of top web series.
    """
    series_data = [
        {
            'rank': 1,
            'name': 'Stranger Things',
            'description': 'When a young boy vanishes, a small town uncovers a mystery involving secret experiments, terrifying supernatural forces, and one strange little girl.',
            'image': 'images/stranger_things.jpg'
        },
        {
            'rank': 2,
            'name': 'Peaky Blinders',
            'description': 'A gangster family epic set in 1900s England, centering on a gang who sew razor blades in the peaks of their caps, and their fierce boss Tommy Shelby.',
            'image': 'images/peaky_blinders.jpg'
        },
        {
            'rank': 3,
            'name': 'Breaking Bad',
            'description': 'A high school chemistry teacher diagnosed with inoperable lung cancer turns to manufacturing and selling methamphetamine in order to secure his family\'s future.',
            'image': 'images/breaking_bad.jpg'
        },
        {
            'rank': 4,
            'name': 'Dark',
            'description': 'A family saga with a supernatural twist, set in a German town, where the disappearance of two young children exposes the relationships among four families.',
            'image': 'images/dark.jpg'
        },
        {
            'rank': 5,
            'name': 'Money Heist',
            'description': 'An unusual group of robbers attempt to carry out the most perfect robbery in Spanish history - stealing 2.4 billion euros from the Royal Mint of Spain.',
            'image': 'images/money_heist.jpg'
        }
    ]
    context = {
        'series_list': series_data
    }
    return render(request, 'index.html', context)
