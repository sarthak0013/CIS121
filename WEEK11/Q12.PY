class TVShow:
    def __init__(self, _title = "unknown", _genre = "unknown"):
        self.title = _title
        self.genre = _genre
    
    def preview(self):
        print("TVshows:\n")

    def __str__(self):
        return f"Title : {self.title} \nGenre : {self.genre}\n"

class NetflixDashboard:
    def __init__(self, _profile = "unknown"):
        self.shows : list[TVShow] = []
        self.profile = _profile
    
    def add_show(self, show : TVShow):
        self.shows.append(show)
    
    def display_recs(self):
        for show in self.shows:
            print(show)
    
    def __str__(self):
        return f"Netflix Dashboard for {self.profile} with {len(self.shows)} shows"

dashboard = NetflixDashboard("UserProfile")
a = TVShow("Breaking Bad","Crime")
b = TVShow("Game Of Thrones","SciFi")

a.preview()
dashboard.add_show(a)
dashboard.add_show(b)
dashboard.display_recs()

