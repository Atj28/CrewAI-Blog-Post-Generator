# from crewai_tools import YoutubeChannelSearchTool

# yt_tool = YoutubeChannelSearchTool(
#     youtube_channel_handle="@krishnaik06"
# )

# docs = yt_tool.load()
# print("Loaded docs:", len(docs))


from crewai_tools import YoutubeChannelSearchTool

yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle="https://www.youtube.com/channel/UCNU_lfiiWBdtULKOw6X0Dig"
)

