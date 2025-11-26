class YouTubeChannel:
    def __init__(self ,name):
        self.name=name
        self.subs=0
        self.videos=0
    def upload(self):
        self.videos+=1
    def add_subs(self,n):
        self.subs+=n
    def info(self):
        print(self.name,self.subs,self.videos)
yt=YouTubeChannel("ApnaCollege")
yt.info()
yt.upload()
yt.add_subs(50)
yt.info()
