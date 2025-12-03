from pytubefix import Playlist 

p = Playlist("https://youtube.com/playlist?list=PLbtI3_MArDOmSKABu09sEs0SxCibd1wgr&si=YMxeGvpsdJAqOCK2")

for video in p.videos:
    video.streams.first().download()