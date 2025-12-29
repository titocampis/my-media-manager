import yt_dlp 

#########################################################################################
#
# Variables
#
#########################################################################################
video_url = "https://www.youtube.com/watch?v=HrgaqGUl8sM&list=RDEMC8fzeVShZE57exsbYjFEsg&index=5"
video_name = "SodaStereo-CorazonDelator"
preferred_quality = 320

#########################################################################################
#
# Method
#
#########################################################################################

def dw_music(video_url, preferred_quality, video_name): 
  '''
  Method to download mp3 audio in best quality from youtube
  '''

  ydl_opts = {
      'format': 'bestaudio/best',
      'outtmpl': f"music/{video_name}",
      'noplaylist': True,
      'postprocessors': [{
          'key': 'FFmpegExtractAudio',
          'preferredcodec': 'mp3',
          'preferredquality': preferred_quality,
      }],
      'progress_with_newline': True,
      'quiet': False
  }

  try:
      with yt_dlp.YoutubeDL(ydl_opts) as ydl:
          ydl.download([video_url])
      print("Download complete.")
  except Exception as e:
      print(f"Error: {e}")

#########################################################################################
#
# Main
#
#########################################################################################        

dw_music(video_url, preferred_quality, video_name)
